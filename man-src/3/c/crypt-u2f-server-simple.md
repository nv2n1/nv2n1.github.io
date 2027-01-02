---
title: "Crypt::U2F::Server::Simple(3)"
name: "crypt-u2f-server-simple"
section: "3"
letter: "c"
url: "/docs/linux/man/3-crypt-u2f-server-simple/"
description: "Crypt::U2F::Server::Simple – Register and Authenticate U2F compatible security devices"
---

<p>Crypt::U2F::Server::Simple – Register and Authenticate U2F compatible security devices</p> <h2>SYNOPSIS</h2>
<pre><code>  use Crypt::U2F::Server:Simple;
  
  my $crypter = Crypt::U2F::Server::Simple-&gt;new(
      appId  =&gt; 'Perl',
      origin =&gt; 'http://search.cpan.org'
  );
  
  # Generate a registration request
  my $registerRequest = $crypter-&gt;registrationChallenge();
  
  # Give $registerRequest to client, receive $registrationData from client
  # NB: if Crypt::U2F::Server::Simple has been recreated (web process for example), challenge
  #     value must be restored (value only, not JSON blob):
  #$crypter-&gt;setChallenge($challenge)
  my ($keyHandle, $userKey) = $crypter-&gt;registrationVerify($registrationData)
  
  # Generate an authentication request (using the previously generated key handle and user key)
  my $authrequest = $crypter-&gt;authenticationChallenge();
  
  # Send $authrequest to client, receive $authSignature
  # NB: if Crypt::U2F::Server::Simple has been recreated (web process for example), challenge
  #     value must be restored (value only, not JSON blob):
  #$crypter-&gt;setChallenge($challenge)
  my $authok = $crypter-&gt;authenticationVerify($authSignature);</code></pre><h2>DESCRIPTION</h2>
<p>This module implements the server side of U2F authentication through Yubico's C library.</p>
<p>Both registration and authentication are two step processes that each must be run in the same instance of this perl module. To clarify You can run registration from another instance than authentication, or even in another program on another server. But, as far as it is currently implemented, you must run both registration steps in the same instance of this module, the same goes for authentication. Needs more testing, really.</p>
<p>A successful registration of a key yields to two scalars, a key handle and a public key. It is <b>your</b> responsibility to keep them safe somewhere and reload them into this module whenever you want to do authentication.</p> <h2>INSTALLATION</h2>
<p>This module requires the Yubico u2f-server shared library installed, please see the official project page at &lt;https://developers.yubico.com/libu2f-server/&gt; on how to do that.</p> <h2>NO MULTITHREADING</h2>
<p>The way this is currently implemented, i doubt very much that multithreadingm will work. Multi-Forking should be OK as long as you only call <b>new()</b> <b>after</b> forking, though. Also using more than one instance of this module in your program. This isn't really tested at the moment, though...</p> <h2>ALPHA WARNING</h2>
<p>As already stated above, at this time Crypt::U2F::Server and Crypt::U2F::Server::Simple have seen only very limited testing and the modules are still subject to change.</p>
<p>That isn't to say that you shouldn't use this at all. Rather, if you are interested, you should test this a lot and report any bugs you find!</p> <h2>FUNCTION DESCRIPTION</h2> <h3><b>lastError()</b></h3>
<p>Probably the most important function of all, therefore mention first. If something goes wrong (but not HorriblyWrong[tm]), you'll get the last error description of whatever happened.</p>
<p>If something fails during <b>new()</b>, call it with the full name:</p>

<pre>    my $oooops = Crypt::U2F::Server::Simple::lastError();
</pre>
<p>If you already got an instance, you can use that as well:</p>

<pre>    my $oooops = $auth-&gt;lastError();
</pre>
<p>Errors are global over all instances of this module.</p>
<p>If things go HorriblyWrong[tm], your program might crash. Or get remote-buffer-overflow-exploited or something. In these case, <b>lastError()</b> might not work reliably. You know, just the usual crypto stuff...</p> <h3><b>new()</b></h3>
<p>This comes in two forms, depending if you do authentication in the same instance as the registration steps.</p>
<p>The simple form (only registration or registration+authentication) only requires the arguments appId and origin:</p>

<pre>    my $auth = Crypt::U2F::Server::Simple-&gt;new(
        appId  =&gt; 'Perl',
        origin =&gt; 'http://search.cpan.org'
    );
</pre>
<p>If you only do authentication, you have to supply the keyHandle and publicKey data as well:</p>

<pre>    my $auth = Crypt::U2F::Server::Simple-&gt;new(
        appId     =&gt; 'Perl',
        origin    =&gt; 'http://search.cpan.org',
        keyHandle =&gt; $keyHandleData
        publicKey =&gt; $publicKeyData
    );
</pre>
<p>For security, i would recommend creating a new instance for each and every authentication request.</p>
<p>If something goes wrong during initialization, $auth will be <i>undef</i>.</p>
<p>To enable Yubico library debug, set debug to 1:</p>

<pre>    my $auth = Crypt::U2F::Server::Simple-&gt;new(
        appId  =&gt; 'Perl',
        origin =&gt; 'http://search.cpan.org',
        debug  =&gt; 1
    );
</pre> <h3><b>registrationChallenge()</b></h3>
<pre>    my $challenge = $auth-&gt;registrationChallenge();
</pre>
<p>Gives you a unique registration challenge on every call. This is a JSON string and should be send to the client (called a &quot;host&quot; for whatever reason) as is.</p>
<p>If something goes wrong, $challenge will be <i>undef</i>.</p>
<p>$challenge is a JSON blob that contains a hash. Here are the main keys</p>
<dl> 
<dt>version: the protocol version</dt> 
 
<dt>appId: the appId given in <b>new()</b></dt> 
 
<dt>challenge: the challenge value</dt> 

</dl> <h3><b>registrationVerify()</b></h3>
<pre>    my ($keyHandle, $publicKey) = $auth-&gt;registrationVerify($reply);
</pre>
<p>If the client (the &quot;host&quot;) accepts the challenge, it will send you another JSON blob ($reply).</p>
<p>If everything goes well and registration succeeds, you will get the key handle and public key of, well client key. If it fails, you will get <i>undef</i>.</p>
<p>$keyHandle and $publicKey will get set internally for direct following authentication in the same instance, you need to store it in some persistent way yourself for future authentication.</p>
<p>As an added bonus, $publicKey will be a binary blob, so you may have to convert it to something like Base64 for easier handling. See MIME::Base64 on how to do that. Make sure you un-encode before loading it into this module!</p> <h3><b>authenticationChallenge()</b></h3>
<p>This function generates an authentication challenge. To do that, it needs keyHandle and publicKey, since this is key dependent.</p>

<pre>    my $challenge = $auth-&gt;authenticationChallenge();
</pre>
<p>Otherwise, this works the same as the registration challenge. You get a JSON blob, send that to the client and get an answer.</p>
<p>The JSON blob structure is described in <b>registrationChallenge()</b> doc.</p> <h3><b>authenticationVerify()</b></h3>
<p>After you get the authentication answer, you need to verify it:</p>

<pre>    my $isValid = $auth-&gt;authenticationVerify($reply);
</pre>
<p>$isValid is true if authentication succeedsr. If something went wrong (library error, fake user), $isValid is false, in which case you can look into <b>lastError()</b> to see what went wrong.</p> <h3><b>setChallenge()</b></h3>
<p>If Crypt::U2F::Server::Simple has been recreated since <b>registrationChallenge()</b> or <b>authenticationChallenge()</b> usage, challenge value must be restored:</p>

<pre>    $auth-&gt;setChallenge($challenge)
</pre>
<p>Note that $challenge must be the string value of challenge, not the JSON blob. See <b>registrationChallenge()</b> doc to get challenge description.</p> <h2>SEE ALSO</h2>
<p>See Crypt::U2F::Server for the low level library if you want better headaches.</p>
<p>There are two examples in the tarball for registration and authentication.</p> <h2>BUGS</h2>
<p>Yes, there should be some in there. First of all, this is crypto stuff, so it's broken by default (it only depends on the time it takes to happen).</p>
<p>Also, at the moment, this module has seen only very limited testing.</p> <h2>AUTHOR</h2>
<dl> 
<dt>Rene Schickbauer, &lt;rene.schickbauer@magnapowertrain.com&gt;</dt> 
 
<dt>Xavier Guimard, &lt;x.guimard@free.fr&gt;</dt> 

</dl> <h2>COPYRIGHT AND LICENSE</h2>
<p>Adapted as a Perl library by Rene 'cavac' Schickbauer</p>
<p>This roughly based on u2f-server.c from Yubico's C library, see &lt;https://developers.yubico.com/libu2f-server/&gt;</p>
<p>In order for this to work, you need to install that library.</p>
<p>This adaption is (C) 2014-2018 Rene 'cavac' Schickbauer and 2018 Xavier Guimard, but as it is based on Yubico's code, the licence below applies!</p>
<p><i>We, the community, would hereby thank Yubico for open sourcing their code!</i></p>

<pre>    /*
    * Copyright (c) 2014 Yubico AB
    * All rights reserved.
    *
    * Redistribution and use in source and binary forms, with or without
    * modification, are permitted provided that the following conditions are
    * met:
    *
    * * Redistributions of source code must retain the above copyright
    * notice, this list of conditions and the following disclaimer.
    *
    * * Redistributions in binary form must reproduce the above
    * copyright notice, this list of conditions and the following
    * disclaimer in the documentation and/or other materials provided
    * with the distribution.
    *
    * THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS
    * &quot;AS IS&quot; AND ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT
    * LIMITED TO, THE IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS FOR
    * A PARTICULAR PURPOSE ARE DISCLAIMED. IN NO EVENT SHALL THE COPYRIGHT
    * OWNER OR CONTRIBUTORS BE LIABLE FOR ANY DIRECT, INDIRECT, INCIDENTAL,
    * SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES (INCLUDING, BUT NOT
    * LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES; LOSS OF USE,
    * DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND ON ANY
    * THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
    * (INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE
    * OF THIS SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
    */
</pre>
