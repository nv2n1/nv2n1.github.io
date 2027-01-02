---
title: "Net::SSH::AuthorizedKey(3)"
name: "net-ssh-authorizedkey"
section: "3"
letter: "n"
url: "/docs/linux/man/3-net-ssh-authorizedkey/"
description: "Net::SSH::AuthorizedKey – Virtual Base Class for SSH Public Keys"
---

<p>Net::SSH::AuthorizedKey – Virtual Base Class for SSH Public Keys</p> <h2>SYNOPSIS</h2>
<pre><code>    use Net::SSH::AuthorizedKey;
      # Either parse a string (without leading whitespace or comments):
    my $key = Net::SSH::AuthorizedKey-&gt;parse( $line );
    if(defined $key) {
          # ssh-1 or ssh-2
        print "Key parsed, type is ", $key-&gt;type(), "\n";
    } else {
        die "Cannot parse key '$line'";
    }
      # ... or create an object yourself:
    my $pubkey = Net::SSH::AuthorizedKey-&gt;new(
        options  =&gt; { from                  =&gt; 'foo@bar.com', 
                      "no-agent-forwarding" =&gt; 1 },
        key      =&gt; "123....890",
        keylen   =&gt; 1024,
        exponent =&gt; 35,
        type     =&gt; "ssh-1",
    );</code></pre><h2>DESCRIPTION</h2>
<p>Net::SSH::AuthorizedKey is a virtual base class for ssh public keys. Real implementations of it are Net::SSH::AuthorizedKey::SSH1 and Net::SSH::AuthorizedKey::SSH2.</p>
<p>The only way to using it directly is by calling its <b>parse()</b> method, and passing it an authorized_keys string (aka a line from an authorized_keys file). If it recognizes either a ssh-1 or a ssh-2 type key, it will return a Net::SSH::AuthorizedKey::SSH1 or a Net::SSH::AuthorizedKey::SSH2 object, both of which support the accessor methods defined in the FIELDS section below.</p>
<p>The <b>as_string()</b> method will cobble the (perhaps modified) fields together and return them as a string suitable as a line for an authorized_keys file.</p> <h3>METHODS</h3>
<dl> 
<dt>&quot;parse( $line )&quot;</dt> 
<dd>Reads in a single text line containing a ssh-1 or ssh-2 key. Returns a Net::SSH::AuthorizedKey::SSH1 or a Net::SSH::AuthorizedKey::SSH2 object, or &quot;undef&quot; in case of an error.</dd> 
<dt>&quot;fingerprint()&quot;</dt> 
<dd>Returns a MD5 hex hash of the parsed key. The hash is unique for functionally identical keys. Fields not contributing to the key's functional uniqueness are ignored.</dd> 
<dt>&quot;error()&quot;</dt> 
<dd>Returns the last parsing error encountered as a text string.</dd> 
<dt>&quot;as_string( )&quot;</dt> 
<dd>Return the object as a string suitable as a autorized_keys line.</dd>
</dl> <h3>FIELDS</h3>
<p>All of the following fields are available via accessors:</p>
<dl> 
<dt>&quot;type&quot;</dt> 
<dd>Type of ssh key, usually &quot;ssh-1&quot; or &quot;ssh-2&quot;.</dd> 
<dt>&quot;key&quot;</dt> 
<dd>Public key, either a long number (ssh-1) or a line of alphanumeric characters (ssh-2).</dd> 
<dt>&quot;keylen&quot;</dt> 
<dd>Length of the key in bit (e.g. 1024).</dd> 
<dt>&quot;exponent&quot;</dt> 
<dd>Two-digit number in front of the key in ssh-1 authorized_keys lines.</dd> 
<dt>&quot;options&quot;</dt> 
<dd>Returns a reference to a hash with options key/value pairs, listed in front of the key.</dd>
</dl> <h3>IMPLEMENTATION REFERENCE</h3>
<p>The key parsers implemented in this distribution are implemented similarily as the authorized_keys file parser in the openssh source distribution.</p>
<p>Openssh contains the authorized_keys parser in its auth2_pubkey.c file. The <b>user_key_allowed2()</b> function opens the file and reads it line by line, ignoring leading whitespace, empty and comment lines.</p>
<p>After that, if a line doesn't contain a plain key, the parser skips ahead until the first whitespace (zooming through quoted areas &quot;...&quot; and interpreting '\&quot;' as an escaped quote), then skips this whitespace and tries to read a key one more time.</p>
<p>Regarding options, the Perl parser isn't as elaborate with semantic peculiarities as openssh's <b>auth_parse_options()</b>, but this might be added in the future.</p> <h2>NOTES FOR SUBCLASS DEVELOPERS</h2>
<p>If you're just using Net::SSH::AuthorizedKey to parse keys, the following section doesn't concern you. It's only relevant if you add new subclasses to this package, on top of what's already provided.</p>
<p>Net::SSH::AuthorizedKey is a (semi-)virtual base class that implements options handling for its SSH1 and SSH2 subclasses.</p>
<p>SSH key lines can contain options that carry values (like command=&quot;ls&quot;) and binary options that are either set or unset (like &quot;no_agent_forwarding&quot;). To distinguish the two, and to provide a set of allowed option names, the subclass has to implement the method <b>option_type()</b>, which takes an option name, and returns</p>
<ul> <li>undef if the option is not supported</li> <li>&quot;s&quot; if the option is a &quot;string&quot; option that carries a value</li> <li>1 if the option is a binary option</li>
</ul>
<p>The subclasses Net::SSH::AuthorizedKey::SSH1 and Net::SSH::AuthorizedKey::SSH2 are doing this already.</p> <h2>LEGALESE</h2>
<p>Copyright 2005-2009 by Mike Schilli, all rights reserved. This program is free software, you can redistribute it and/or modify it under the same terms as Perl itself.</p> <h2>AUTHOR</h2>
<p>2005, Mike Schilli &lt;m@perlmeister.com&gt;</p>
