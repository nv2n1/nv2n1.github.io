---
title: "Web::ID::Certificate::Generator(3)"
name: "web-id-certificate-generator"
section: "3"
letter: "w"
url: "/docs/linux/man/3-web-id-certificate-generator/"
description: "Web::ID::Certificate::Generator – role for Web::ID::Certificate"
---

<p>Web::ID::Certificate::Generator – role for Web::ID::Certificate</p> <h2>SYNOPSIS</h2>
<pre><code> use Web::ID::Certificate::Generator;
 
 my %options = (
   cert_output       =&gt; '/home/alice/webid.p12',
   passphrase        =&gt; 's3cr3t s0urc3',
   rdf_output        =&gt; '/home/alice/public_html/foaf.rdf',
   subject_alt_names =&gt; [
     Web::ID::SAN::URI-&gt;new(
       value =&gt; 'http://example.com/~alice/foaf.rdf#me',
     ),
     Web::ID::SAN::Email-&gt;new(
       value =&gt; 'alice@example.com',
     ),
   ],
   subject_name      =&gt; 'Alice Jones',
   subject_locality  =&gt; 'Lewes',
   subject_region    =&gt; 'East Sussex',
   subject_country   =&gt; 'GB',   # ISO 3166-1 alpha-2 code
 );
 
 my $cert = Web::ID::Certificate-&gt;generate(%options);</code></pre><h2>DESCRIPTION</h2>
<p>This is a role that may be applied to Web::ID::Certificate. It is not consumed by Web::ID::Certificate by default as I was trying to avoid tainting the class with the horror that's found in this role.</p>
<p>The &quot;import&quot; routine of this package applies the role to Web::ID::Certificate, so it is sufficient to do:</p>

<pre> use Web::ID::Certificate::Generator;
</pre>
<p>You don't need to muck around with &quot;apply_all_roles&quot; yourself.</p> <h3>Constructor</h3>
<dl> 
<dt>generate(%options)</dt> 
<dd>Generates a brand new WebID-enabled certificate.</dd>
</dl> <h3>Options</h3>
<p>The following options can be passed to &quot;generator&quot;</p>
<ul> <li>&quot;cert_output&quot; <p>A passphrase-protected PKCS12 certificate file is generated as part of the certificate generation process. The PKCS12 file is what you'd typically import into a browser.</p> <p>You can pass a scalar reference, in which case the PKCS12 data will be written to that scalar; or a file handle or string file name.</p> <p>This is a required option.</p> </li> <li>&quot;passphrase&quot; <p>The password for the PKCS12 file.</p> <p>This is a required option.</p> </li> <li>&quot;rdf_output&quot; <p>RDF data is also generated as part of the certificate generation process.</p> <p>Again a file handle or string file name can be passed, or an RDF::Trine::Model.</p> <p>This is a required option.</p> </li> <li>&quot;subject_alt_names&quot; <p>List of Web::ID::SAN objects to generate the certificate's subjectAltNames field. You want at least one Web::ID::SAN::URI in there.</p> <p>This is a required option.</p> </li> <li>&quot;subject_name&quot; <p>The name of the person who will hold the certificate. (e.g. &quot;Alice Smith&quot;.)</p> <p>This is a required option.</p> </li> <li>&quot;subject_org&quot; <p>The certificate holder's organisation.</p> <p>Not required.</p> </li> <li>&quot;subject_locality&quot; <p>The locality (e.g. city) of the certificate holder's address.</p> <p>Not required.</p> </li> <li>&quot;subject_region&quot; <p>The region (e.g. state or county) of the certificate holder's address.</p> <p>Not required.</p> </li> <li>&quot;subject_country&quot; <p>Two letter ISO code for the country of the certificate holder's address.</p> <p>Not required.</p> </li> <li>&quot;openssl_path&quot; <p>The path to the OpenSSL binary. Yes that's right, this role calls the OpenSSL binary via &quot;system&quot; calls. Defaults to automatic discovery via Web::ID::Util::FindOpenSSL.</p> </li> <li>&quot;key_size&quot; <p>Key size in bits. Defaults to 1024. Bigger keys are more secure. Keys bigger than 2048 bits will take a ridiculously long time to generate. Keys less than 512 bits are pretty poor.</p> </li> <li>&quot;not_after&quot; <p>Date when the certificate should expire, as a DateTime object. Defaults to 365 days.</p> </li>
</ul> <h2>BUGS AND LIMITATIONS</h2>
<p>Generating the private key results in shedloads of nasty crud being spewed out on STDERR.</p>
<p>Please report any bugs to &lt;http://rt.cpan.org/Dist/Display.html?Queue=Web-ID&gt;.</p> <h2>SEE ALSO</h2>
<p>Web::ID, Web::ID::Certificate.</p> <h2>AUTHOR</h2>
<p>Toby Inkster &lt;tobyink@cpan.org&gt;.</p> <h2>COPYRIGHT AND LICENCE</h2>
<p>This software is copyright (c) 2012 by Toby Inkster.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p> <h2>DISCLAIMER OF WARRANTIES</h2>
<p>THIS PACKAGE IS PROVIDED &quot;AS IS&quot; AND WITHOUT ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, WITHOUT LIMITATION, THE IMPLIED WARRANTIES OF MERCHANTIBILITY AND FITNESS FOR A PARTICULAR PURPOSE.</p>
