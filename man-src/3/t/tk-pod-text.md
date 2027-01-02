---
title: "Tk::Pod::Text(3)"
name: "tk-pod-text"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-pod-text/"
description: "Tk::Pod::Text – Pod browser widget"
---

<p>Tk::Pod::Text – Pod browser widget</p> <h2>SYNOPSIS</h2>
<pre><code>    use Tk::Pod::Text;
    $pod = $parent-&gt;Scrolled("PodText",
                             -file       =&gt; $file,
                             -scrollbars =&gt; "osoe",
                            );
    $file = $pod-&gt;cget('-path');   # ?? the name path is confusing :-(</code></pre><h2>DESCRIPTION</h2>
<p><b>Tk::Pod::Text</b> is a readonly text widget that can display Pod documentation.</p> <h2>OPTIONS</h2>
<dl> 
<dt>-file</dt> 
<dd>The named (pod) file to be displayed.</dd> 
<dt>-path</dt> 
<dd>Return the expanded path of the currently displayed Pod. Useable only with the &quot;cget&quot; method.</dd> 
<dt>-poddone</dt> 
<dd>A callback to be called if parsing and displaying of the Pod is done.</dd> 
<dt>-wrap</dt> 
<dd>Set the wrap mode. Default is &quot;word&quot;.</dd> 
<dt>-scrollbars</dt> 
<dd>The position of the scrollbars, see also Tk::Scrolled. By default, the vertical scrollbar is on the right on Windows systems and on the left on X11 systems. <p>Note that it is not necessary and usually will do the wrong thing if you put a &quot;Tk::Pod::Text&quot; widget into a &quot;Scrolled&quot; component.</p> </dd>
</dl>
<p>Other options are propagated to the embedded Tk::More widget.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt>TKPODDEBUG</dt> 
<dd>Turn debugging mode on if set to a true value.</dd> 
<dt>TKPODPRINT</dt> 
<dd>Use the specified program for printing the current pod. If the string contains a %s, then filename substitution is used, otherwise the filename of the Pod document is appended to the value of &quot;TKPODPRINT&quot;. Here is a silly example to send the Pod to a web browser:  <pre>    env TKPODPRINT=&quot;pod2html %s &gt; %s.html; galeon %s.html&quot; tkpod ...
    </pre> </dd> 
<dt>TKPODEDITOR</dt> 
<dd>Use the specified program for editing the current pod. If &quot;TKPODEDITOR&quot; is not specified then the first defined value of &quot;XEDITOR&quot;, &quot;VISUAL&quot;, or &quot;EDITOR&quot; is used on Unix. As a last fallback, &quot;ptked&quot; or &quot;vi&quot; are used, depending on platform and existance of a terminal.</dd> 
<dt>TKPODMANVIEWER</dt> 
<dd>Use the specified program as the manpage viewer. The manpage viewer should accept a manpage URL (&quot;man://&quot;<i>manpage</i>(<i>section</i>)). Alternatively the special viewer &quot;internal&quot; may be used. As fallback, the default GNOME and/or KDE manpage viewer will be called.</dd>
</dl> <h2>SEE ALSO</h2>
<p>Tk::More Tk::Pod Tk::Pod::SimpleBridge Tk::Pod::Styles Tk::Pod::Search Tk::Pod::Search_db perlpod tkpod perlindex</p> <h2>KNOWN BUGS</h2>
<p>See TODO file of Tk-Pod distribution</p> <h2>POD TO VERIFY <b>PodText</b> WIDGET</h2>
<p>For <b>PodText</b> see Tk::Pod::Text.</p>
<p>A &quot;fixed width&quot; font.</p>
<p>Text in <i>slant italics</i>.</p>
<p>A &lt;=for&gt; paragraph is hidden between here</p>
<p>and there.</p>
<p>A file: <i>/usr/local/bin/perl</i>. A variable $a without markup.</p>
<p>boofar is in S&lt;&gt;.</p>
<p>Indexed items are not supported in Tk::Pod.</p>
<p>Zero-effect formatting.</p>
<p>German umlauts:</p>
<dl> 
<dt>auml: ä ä,</dt> 
 
<dt>Auml: Ä Ä,</dt> 
 
<dt>ouml: ö ö,</dt> 
 
<dt>Ouml: Ö Ö,</dt> 
 
<dt>Uuml: ü ü,</dt> 
 
<dt>Uuml: Ü Ü,</dt> 
 
<dt>sz: ß ß.</dt> 

</dl>
<p>Unicode outside Latin1 range: € (euro sign).</p>
<p>Pod with umlaut: ExtUtils::MakeMaker.</p>
<p>Details: perlpod or perl, perlfunc.</p>
<p>External links: &lt;http://www.cpan.org&gt; (URL), URL with link text &lt;http://www.cpan.org&gt;, perl (man page), Berliner Fernsehturm &lt;geo:52.520685,13.409461&gt; (geo: URL)</p>
<p>Links to local sections: a section (SYNOPSIS), an item (-file, currently wrong), a working item (auml).</p>
<p>Links to external sections: a section (DESCRIPTION in perl.pod), an item (Uncuddled elses in perlstyle.pod).</p>
<p>Here some code in a as is paragraph</p>

<pre>    use Tk;
    my $mw = MainWindow-&gt;new;
    ...
    MainLoop
    __END__
</pre>
<p>Fonts: &quot;fixed&quot;, <b>bold</b>, <i>italics</i>, normal, or file <i>/path/to/a/file</i></p>
<p>Mixed Fonts: <b></b><b>&quot;bold-fixed&quot;</b><b></b>, <b></b><b><i>bold-italics</i></b><b></b></p>
<p>Non-breakable text: The quick brown fox jumps over the lazy fox.</p>
<p>Modern Pod constructs (multiple &lt;&gt;): <i>italic</i>, &quot;fixed with embedded &lt; and &gt;&quot;.</p>
<p>Itemize with numbers:</p>
<dl> 
<dt>1.</dt> 
<dd>First</dd> 
<dt>2.</dt> 
<dd>Second</dd> 
<dt>3.</dt> 
<dd>Thirs</dd>
</dl>
<p>Itemize with bullets:</p>
<ul> <li>First</li> <li>Second</li> <li>Thirs</li>
</ul> <h2>TESTING HEAD1</h2> <h3>TESTING HEAD2</h3>
<p><i>TESTING HEAD3</i></p>
<p>TESTING HEAD4</p>
<p>Other Pod docu: Tk::Font, Tk::BrowseEntry (not underlined, but double-clickable in Tk::Pod)</p> <h2>AUTHOR</h2>
<p>Nick Ing-Simmons &lt;<i>nick@ni-s.u-net.com</i>&gt;</p>
<p>Current maintainer is Slaven Rezić &lt;<i>slaven@rezic.de</i>&gt;.</p>
<p>Copyright (c) 1998 Nick Ing-Simmons. Copyright (c) 2015 Slaven Rezic. All rights reserved. This program is free software; you can redistribute it and/or modify it under the same terms as Perl itself.</p>
