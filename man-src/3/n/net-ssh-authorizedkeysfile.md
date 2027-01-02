---
title: "Net::SSH::AuthorizedKeysFile(3)"
name: "net-ssh-authorizedkeysfile"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh-authorizedkeysfile/"
description: "Net::SSH::AuthorizedKeysFile – Read and modify ssh's authorized_keys files"
---

<p>Net::SSH::AuthorizedKeysFile – Read and modify ssh's authorized_keys files</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSH::AuthorizedKeysFile;
        # Reads $HOME/.ssh/authorized_keys by default
    my $akf = Net::SSH::AuthorizedKeysFile-&gt;new();
    $akf-&gt;read("authorized_keys");
        # Iterate over entries
    for my $key ($akf-&gt;keys()) {
        print $key-&gt;as_string(), "\n";
    }
        # Modify entries:
    for my $key ($akf-&gt;keys()) {
        $key-&gt;option("from", 'quack@quack.com');
        $key-&gt;keylen(1025);
    }
        # Save changes back to $HOME/.ssh/authorized_keys
    $akf-&gt;save() or die "Cannot save";</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSH::AuthorizedKeysFile reads and modifies &quot;authorized_keys&quot; files. &quot;authorized_keys&quot; files contain public keys and meta information to be used by &quot;ssh&quot; on the remote host to let users in without having to type their password.</p> <h2>METHODS</h2>
<dl> 
<dt>&quot;new&quot;</dt> 
<dd>Creates a new Net::SSH::AuthorizedKeysFile object and reads in the authorized_keys file. The filename defaults to &quot;$HOME/.ssh/authorized_keys&quot; unless overridden with  <pre>    Net::SSH::AuthorizedKeysFile-&gt;new( file =&gt; &quot;/path/other_authkeys_file&quot; );
    </pre> <p>Normally, the &quot;read&quot; method described below will just silently ignore faulty lines and only gobble up keys that either one of the two parsers accepts. If you want it to be stricter, set</p>  <pre>    Net::SSH::AuthorizedKeysFile-&gt;new( file   =&gt; &quot;authkeys_file&quot;,
                                       abort_on_error =&gt; 1 );
    </pre> <p>and read will immediately abort after the first faulty line. Also, the key parsers are fairly lenient in default mode. Adding</p>  <pre>    strict =&gt; 1
    </pre> <p>adds sanity checks before a key is accepted.</p> </dd> 
<dt>&quot;read&quot;</dt> 
<dd>Reads in the file defined by <b>new()</b>. By default, strict mode is off and <b>read()</b> will silently ignore faulty lines. If it's on (see <b>new()</b> above), <b>read()</b> will immediately abort after the first faulty line. A textual description of the last error will be available via <b>error()</b>.</dd> 
<dt>&quot;content&quot;</dt> 
<dd>Contains the original file content, read by &quot;read()&quot; earlier. Can be used to set arbitrary content:  <pre>    $keysfile-&gt;content( &quot;some\nrandom\nlines\n&quot; );
    </pre> <p>and have &quot;parse()&quot; operate on a string instead of an actual file this way.</p> </dd> 
<dt>&quot;keys&quot;</dt> 
<dd>Returns a list of Net::SSH::AuthorizedKey objects. Methods are described in Net::SSH::AuthorizedKey.</dd> 
<dt>&quot;as_string&quot;</dt> 
<dd>String representation of all keys, ultimately the content that gets written out when calling the &quot;save()&quot; method. Note that comments from the original file are lost.</dd> 
<dt>&quot;save&quot;</dt> 
<dd>Write changes back to the authorized_keys file using the <b>as_string()</b> method described above. Note that comments from the original file are lost. Optionally takes a file name parameter, so calling &quot;$akf-&gt;save(&quot;foo.txt&quot;)&quot; will save the data in the file &quot;foo.txt&quot; instead of the file the data was read from originally. Returns 1 if successful, and undef on error. In case of an error, <b>error()</b> contains a textual error description.</dd> 
<dt>&quot;sanity_check&quot;</dt> 
<dd>Run a sanity check on the currently selected authorized_keys file. If it contains insanely long lines, then parsing with <b>read()</b> (and potential crashes because of out-of-memory errors) should be avoided.</dd> 
<dt>&quot;ssh_dir( [$user] )&quot;</dt> 
<dd>Locate the .ssh dir of a given user. If no user name is given, ssh_dir will look up the .ssh dir of the effective user. Typically returns something like &quot;/home/gonzo/.ssh&quot;.</dd> 
<dt>&quot;path_locate( [$user] )&quot;</dt> 
<dd>Locate the authorized_keys file of a given user. Typically returns something like &quot;/home/gonzo/.ssh/authorized_keys&quot;. See &quot;ssh_dir()&quot; for how the containing directory is located with and without a given user name.</dd> 
<dt>&quot;error&quot;</dt> 
<dd>Description of last error that occurred.</dd>
</dl> <h2>LEGALESE</h2>
<p>Copyright 2005-2009 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2005, Mike Schilli &lt;m@perlmeister.com&gt;</p>
