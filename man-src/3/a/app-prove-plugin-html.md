---
title: "App::Prove::Plugin::HTML(3)"
name: "app-prove-plugin-html"
section: "3"
letter: "a"
url: "/docs/linux/man/3-app-prove-plugin-html/"
description: "App::Prove::Plugin::HTML – a prove plugin for HTML output"
---

<p>App::Prove::Plugin::HTML – a prove plugin for HTML output</p> <h2>SYNOPSIS</h2>
<pre><code> # command-line usage:
 prove -m -P HTML=outfile:out.html,css_uri:style.css,js_uri:foo.js,force_inline_css:0
 # NOTE: this is currently in alpha, this usage will likely change!</code></pre><h2>DESCRIPTION</h2>
<p>This is a quick &amp; dirty second attempt at making TAP::Formatter::HTML easier to use from the command line. It will change once App::Prove has better support for plugins than need to take cmdline data.</p>
<p>The original goal was to be able to specify all the args on the cmdline, ala:</p>

<pre>  prove --html=output.html --css-uri foo.css --css-uri bar.css --force-inline-css 0
</pre>
<p>But this is currently not possible with the way the App::Prove plugin system works.</p>
<p>As a compromise, you must use the following syntax:</p>

<pre>  prove -P HTML=arg1:val1,arg2:val2,...
</pre>
<p>Where <i>argN</i> is any TAP::Formatter::HTML parameter that is configurable via %ENV.</p> <h3>Example</h3>
<pre>  prove -P HTML=outfile:out.html,css_uri:style.css,js_uri:foo.js,force_inline_css:0
</pre>
<p>This will cause prove to load this plugin, which loads TAP::Formatter::HTML for you, and sets <i>formatter</i> to &quot;TAP::Formatter::HTML&quot; to save you some typing.</p>
<p>To configure TAP::Formatter::HTML, the following %ENV vars are set:</p>

<pre>  TAP_FORMATTER_HTML_OUTFILE=out.html
  TAP_FORMATTER_HTML_FORCE_INLINE_CSS=0
  TAP_FORMATTER_HTML_CSS_URIS=style.css
  TAP_FORMATTER_HTML_JS_URIS=func.js
</pre>
<p>Yes, you can pass 2 or more <i>css_uri</i> or <i>js_uri</i> args.</p> <h3>%ENV vars?!</h3>
<p>Briefly, App::Prove currently only lets you specify the &quot;formatter_class&quot; for TAP::Harness, it doesn't let you instantiate a formatter, or pass config to the formatter.</p>
<p><i>Yes, I know </i><i>%ENV</i><i> vars are a horrible way to do things.</i> If it bugs you too, then join the TAP::Harness devs and help us fix it ;-).</p> <h2>BUGS</h2>
<p>Please use http://rt.cpan.org to report any issues.</p> <h2>AUTHOR</h2>
<p>Steve Purkis &lt;spurkis@cpan.org&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2008-2010 Steve Purkis &lt;spurkis@cpan.org&gt;, S Purkis Consulting Ltd. All rights reserved.</p>
<p>This module is released under the same terms as Perl itself.</p> <h2>SEE ALSO</h2>
<p>prove, App::Prove, TAP::Formatter::HTML</p>
