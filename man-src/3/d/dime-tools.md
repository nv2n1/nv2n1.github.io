---
title: "DIME::Tools(3)"
name: "dime-tools"
section: "3"
letter: "d"
url: "/docs/linux/man/3-dime-tools/"
description: "DIME::Tools – modules for parsing and generate DIME messages"
---

<p>DIME::Tools – modules for parsing and generate DIME messages</p> <h2>SYNOPSIS</h2>
<p>Generating DIME messages</p><pre><code>                my $payload = DIME::Payload-&gt;new();
                $payload-&gt;attach(Path =&gt; "/mydata/index.html",
                                 MIMEType =&gt; 'text/html',
                                 Dynamic =&gt; 1);
                my $payload2 = DIME::Payload-&gt;new();
                $payload2-&gt;attach( Data =&gt; "HELLO WORLD!!!",
                                   MIMEType =&gt; 'text/plain' );
                my $message = DIME::Message-&gt;new();
        my $payload = DIME::Payload-&gt;new();
        $payload-&gt;attach(Path =&gt; "/mydata/index.html",
                         MIMEType =&gt; 'text/html',
                         Dynamic =&gt; 1);
                $message-&gt;add_payload($payload);
                $message-&gt;add_payload($payload2);
                # Print the encoded message to STDOUT
                $message-&gt;print(\*STDOUT);</code></pre><p>Parsing DIME messages</p><pre><code>        my $parser = DIME::Parser-&gt;new();
                # Open a file with a dime encoded message
        $f = IO::File-&gt;new("dime.message","r");
        my $message = $parser-&gt;parse($f);
        $f-&gt;close();
                # Print the content of each payload to STDOUT
        for my $i ($message-&gt;payloads())
        {
                print $i-&gt;print_content(\*STDOUT);
        }</code></pre><h2>DESCRIPTION</h2>
<p>DIME-tools is a collection of DIME:: modules for parsing and generating DIME encoded messages (Direct Internet Message Encapsulation). DIME-tools support single-record and chunked payloads for sending big attachments.</p>
<p>This distribution hasn't been actively developed since 2004. Subsequent releases have been to get the distribution following CPAN conventions, as there is one distribution depending on it</p> <h2>GENERATING MESSAGES</h2>
<p>For any content you want to send in a message, you have to create a Payload object:</p>

<pre>        my $payload = DIME::Payload-&gt;new();
        $payload-&gt;attach(Path =&gt; &quot;/mydata/index.html&quot;,
                         MIMEType =&gt; 'text/html',
                         Dynamic =&gt; 1);
</pre>
<p>With the attach method you can specify the next keys:</p>
<dl> 
<dt><b>Path</b>:</dt> 
<dd>the name of the file you want to attach to the payload object. If the data you want to attach isn't in a file, you can use the Data key.</dd> 
<dt><b>Data</b>:</dt> 
<dd>it's the reference to a scalar in which you store the data you want to attach.</dd> 
<dt><b>Dynamic</b>:</dt> 
<dd>if Path is declared, the data is not loaded fully in memory. The only that you attach to the payload object is the name of the file of the Path key, not the content itself.</dd> 
<dt><b>Chunked</b>:</dt> 
<dd>if it's declared, it represents the size of the chunk records in bytes. If you don't declare it, the message will not be chunked.</dd> 
<dt><b>MIMEType</b>:</dt> 
<dd>the type of the payload. It must be a string with a MIME standard type. Other possibility is to use URIType.</dd> 
<dt><b>URIType</b>:</dt> 
<dd>specifies an URI that defines that type of the content.</dd>
</dl> <h2>ATTACH A PAYLOAD TO A MESSAGE</h2>
<pre>        my $message = DIME::Message-&gt;new();
        $message-&gt;add_payload($payload);
</pre> <h2>PRINT A ENCODED MESSAGE</h2>
<pre>        # Print prints to any IO::Handle
        $message-&gt;print(\*STDOUT);
        or
        # print_data returns a reference to a scalar
        print ${$message-&gt;print_data()};
</pre> <h2>PARSING MESSAGES</h2>
<p>All you have to do is create a DIME::Parser object and call the parse method with a IO::Handle to a DIME message. Then you can iterate over the $message-&gt;<b>payloads()</b> array to get the contents of the message:</p>

<pre>        my $parser = DIME::Parser-&gt;new();
        $f = IO::File-&gt;new(&quot;dime.message&quot;,&quot;r&quot;);
        my $message = $parser-&gt;parse($f);
        $f-&gt;close();
        for my $i ($message-&gt;payloads())
        {
                print $i-&gt;print_content(\*STDOUTs);
        }
</pre>
<p>You can also call to parse_data if you have a DIME message in a scalar variable:</p>

<pre>        my $dime_message;
        my $message = $parser-&gt;parse_data(\$dime_message);
</pre>
<p>And call print_content_data if what you want is to get a reference to the content-data.</p> <h2>SEE ALSO</h2>
<p>Direct Internet Message Encapsulation draft: <br/> http://www.gotdotnet.com/team/xml_wsspecs/dime/dime.htm</p>
<p>DIME::Message, DIME::Payload, DIME::Record.</p> <h2>AUTHOR</h2>
<p>Domingo Alcazar Larrea, &lt;dalcazar@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2004 Domingo Alcázar Larrea</p>
<p>This program is free software; you can redistribute it and/or modify it under the terms of the version 2 of the GNU General Public License as published by the Free Software Foundation.</p>
<p>This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
<p>You should have received a copy of the GNU General Public License along with this program; if not, write to the Free Software Foundation, Inc., 59 Temple Place - Suite 330, Boston, MA 02111-1307</p>
