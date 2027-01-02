---
title: "IRC::Formatting::HTML(3)"
name: "irc-formatting-html"
section: "3"
letter: "i"
url: "/docs/linux/man/3-irc-formatting-html/"
description: "IRC::Formatting::HTML – Convert between HTML and IRC formatting"
---

<p>IRC::Formatting::HTML – Convert between HTML and IRC formatting</p> <h2>VERSION</h2>
<p>Version 0.29</p> <h2>SYNOPSIS</h2>
<p>Convert raw IRC formatting to HTML</p><pre><code>    use IRC::Formatting::HTML qw/irc_to_html html_to_irc/;
    ...
    my $irctext = "\002\0031,2Iron &amp; Wine";
    my $html = irc_to_html($irctext);
    print $html
    # the above will print:
    # &lt;span style="font-weight: bold;color: #000; background-color: #008"&gt;Iron &amp;amp; Wine&lt;/span&gt;
    ...
    my $html = "&lt;b&gt;&lt;em&gt;Nicotine and gravy&lt;/em&gt;&lt;/b&gt;";
    my $irctext = html_to_irc($html);
    print $html;
    
    # the above will print:
    # \002\026Nicotine and Gravy\002\026</code></pre><h2>FUNCTIONS</h2> <h3>irc_to_html</h3>
<p>irc_to_html($irctext, invert =&gt; &quot;italic&quot;)</p>
<p>Takes an irc formatted string and returns the HTML version. Takes an option to treat inverted text as italic text.</p> <h3>html_to_irc</h3>
<p>html_to_irc($html)</p>
<p>Takes an HTML string and returns an irc formatted string</p> <h2>AUTHOR</h2>
<p>Lee Aylward, &lt;leedo@cpan.org&gt;</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-irc-formatting-html at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=IRC-Formatting-HTML&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<p>You can find documentation for this module with the perldoc command.</p>

<pre>    perldoc IRC::Formatting::HTML
</pre>
<p>You can also look for information at:</p>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=IRC-Formatting-HTML&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/IRC-Formatting-HTML&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/IRC-Formatting-HTML&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/IRC-Formatting-HTML/&gt;</p> </li>
</ul> <h2>ACKNOWLEDGEMENTS</h2>
<p>This is a direct port of Sam Stephenson's ruby version.</p> <h2>COPYRIGHT &amp; LICENSE</h2>
<p>Copyright 2009 Lee Aylward, all rights reserved.</p>
<p>This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
