---
title: "Mail::MboxParser::Mail::Body(3)"
name: "mail-mboxparser-mail-body"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mail-mboxparser-mail-body/"
description: "Mail::MboxParser::Mail::Body – rudimentary mail-body object"
---

<p>Mail::MboxParser::Mail::Body – rudimentary mail-body object</p> <h2>SYNOPSIS</h2>
<pre><code>    use Mail::MboxParser;
    [...]
    # $msg is a Mail::MboxParser::Mail
    my $body = $msg-&gt;body(0);
    # or preferably
    my $body = $msg-&gt;body($msg-&gt;find_body);
    for my $line ($body-&gt;signature) { print $line, "\n" }
    for my $url ($body-&gt;extract_urls(unique =&gt; 1)) {
        print $url-&gt;{url}, "\n";
        print $url-&gt;{context}, "\n";
    }</code></pre><h2>DESCRIPTION</h2>
<p>This class represents the body of an email-message. Since emails can have multiple MIME-parts and each of these parts has a body it is not always easy to say which part actually holds the text of the message (if there is any at all). Mail::MboxParser::Mail::find_body will help and suggest a part.</p> <h2>METHODS</h2>
<dl> 
<dt><b>as_string ([strip_sig =&gt; 1])</b></dt> 
<dd>Returns the textual representation of the body as one string. Decoding takes place when the mailbox has been opened using the decode =&gt; 'BODY' | 'ALL' option. <p>If 'strip_sig' is set to a true value, the signature is stripped from the string.</p> </dd> 
<dt><b>as_lines ([strip_sig =&gt; 1])</b></dt> 
<dd>Sames as <b>as_string()</b> just that you get an array of lines with newlines attached to each line. <p><b>NOTE:</b> When the body is actually some encoded binary data (most commonly such a body is base64-encoded), you can still use this method. Then you wont really get proper lines. Instead you get chunks of binary data that you should concatenate as in</p>  <pre>    my $binary = join &quot;&quot;, $body-&gt;as_lines;
    </pre> <p>If 'strip_sig' is set to a true value, the signature is stripped from the string.</p> </dd> 
<dt><b>signature</b></dt> 
<dd>Returns the signature of a message as an array of lines. Trailing newlines are already removed. <p>$body-&gt;error returns a string if no signature has been found.</p> </dd> 
<dt><b>extract_urls</b></dt> 
 
<dt><b>extract_urls (unique =&gt; 1)</b></dt> 
<dd>Returns an array of hash-refs. Each hash-ref has two fields: 'url' and 'context' where context is the line in which the 'url' appeared. <p>When calling it like $mail-&gt;extract_urls(unique =&gt; 1), duplicate URLs will be filtered out regardless of the 'context'. That's useful if you just want a list of all URLs that can be found in your mails.</p> <p>$body-&gt;<b>error()</b> will return a string if no URLs could be found within the body.</p> </dd> 
<dt><b>quotes</b></dt> 
<dd>Returns a hash-ref of array-refs where the hash-keys are the several levels of quotation. Each array-element contains the paragraphs of this quotation-level as one string. Example:  <pre>        my $quotes = $msg-&gt;body($msg-&gt;find_body)-&gt;quotes;
        print $quotes-&gt;{1}-&gt;[0], &quot;\n&quot;;
        print $quotes-&gt;{0}-&gt;[0], &quot;\n&quot;;
    </pre> <p>This should print the first paragraph of the mail-body that has been quoted once and below that the paragraph that supposedly is the reply to this paragraph. Perhaps thus:</p>  <pre>        &gt; I had been trying to work with the CGI module 
        &gt; but I didn't yet fully understand it.
        Ah, it is tricky. Have you read the CGI-FAQ that 
        comes with the module?
    </pre> <p>Mark that empty lines will not be ignored and are part of the lines contained in the array of $quotes-&gt;{0}.</p> <p>So below is a little code-snippet that should, in most cases, restore the first 5 paragraphs (containing quote-level 0 and 1) of an email:</p>  <pre>        for (0 .. 4) {
                print $quotes-&gt;{0}-&gt;[$_];
                print $quotes-&gt;{1}-&gt;[$_];
        }
    </pre> <p>Since <b>quotes()</b> considers an empty line between two quotes paragraphs as a paragraph in $quotes-&gt;{0}, the paragraphs with one quote and those with zero are balanced. That means:</p> <p>scalar @{$quotes-&gt;{0}} - DIFF == scalar @{$quotes-&gt;{1}} where DIFF is element of {-1, 0, 1}.</p> <p>Unfortunately, <b>quotes()</b> can up to now only deal with '&gt;' as quotation-marks.</p> </dd>
</dl> <h2>VERSION</h2>
<p>This is version 0.55.</p> <h2>AUTHOR AND COPYRIGHT</h2>
<p>Tassilo von Parseval &lt;tassilo.von.parseval@rwth-aachen.de&gt;</p>
<p>Copyright (c) 2001-2005 Tassilo von Parseval. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
