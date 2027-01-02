---
title: "netrik(1)"
name: "netrik"
section: "1"
letter: "n"
url: "/docs/linux/man/1-netrik/"
description: "netrik – The ANTRIK internet browser"
---

<p>netrik – The AN<b>TRIK</b> inter<b>net</b> browser</p>
 <h2>SYNOPSIS</h2>
<p>netrik [options] URL or filename</p><p>netrik -</p><h2>DESCRIPTION</h2>
<p><b>netrik</b> is an advanced text mode HTML (WWW) browser, that is to say a web browser running on character cell displays (linux console, xterm etc.) -- not unlike w3m, links or lynx.</p>
<p>When invoked with a filename or URL as argument, the specified document is loaded and displayed in interactive mode, so you can start browsing the web or some local HTML repository from there. (Alternatively the document can be just layouted and dumped to the screen, see <b>OPTIONS</b> below.)</p>
<p>When invoked with '-' instead of a file/URL, an HTML document is read from standard input, and displayed just the same.</p>
<p>If some file name/URL is present in the configuration file (<i>~/.netrikrc</i>), you can also start netrik without any non-option arguments; the one from the config file will be loaded then. See <b>netrikrc</b>(5) for details.</p>
<p>When multiple non-option arguments are specified, netrik simply takes the last one, and ignores the others. (This is for the above to work.)</p>
<p>The type of the resource to load is automatically determined from the argument. If it starts with &quot;http://&quot;, &quot;ftp://&quot; or &quot;file://&quot;, the corresponding type is used. If none of these is specified, netrik tries to guess the type: First it tries to open a local file of the given name, and if that fails, it tries HTTP. Only if both fail, an error is generated. (See <b>EXAMPLES</b> below.)</p>
<p>Local files can be also compressed by gzip or bzip2, which is handled transparently, meaning the &quot;.gz&quot; or &quot;.bz2&quot; extension needn't be given in the URL.</p>
<p>Once in the pager, you can explore the web interactively, as with any other web browser. The keyboard commands should look familiar if you know vi (or some of the myriads of programs with vi-like keys) as well as lynx: Use the 'j' and 'k' keys to move around, the up and down arrow keys (or capital 'J' and 'K') to select links, and the &lt;return&gt; key to follow links. See <b>PAGER COMMANDS</b> below for a description of other useful commands. <br/> (default)</p> <h2>OPTIONS</h2>
<p>Note: <b>netrik</b> is still in early development state; options are subject to changes.</p>
<dl> 
<dt><b>--no-term-width</b></dt> 
<dd>When using the pager, this causes a page that contains extremely long words to be rendered wider than the screen, instead of breaking the word. Note however that side scrolling isn't implemented yet -- you won't be able to see the end of the line when using this option... In dump mode, this option causes usage of the default width of 80 columns instead of what the terminal definition says. (Words are always broken in dump mode.)  </dd> 
<dt><b>--fussy-html</b></dt> 
<dd>Abort on any HTML syntax errors or warnings encountered. A short error description is printed. (This description may not be terribly useful at times...) This mode is primarily intended for HTML debugging. (Note however that <b>netrik</b> may oversee some errors; but most are reported.)</dd> 
<dt><b>--clean-html</b></dt> 
<dd>Do not abort on HTML syntax errors. Error descriptions are printed for every syntax error (or warning), but <b>netrik</b> tries to parse the page anyhow. Workarounds are used for some typical syntax errors (e.g. unescaped '&lt;' or '&amp;' characters); other errors are ignored. After the whole page is loaded, if some error(s) were found, a warning message is printed (according to the severity of the worst encountered bug), and the pager starts after a keypress.</dd> 
<dt><b>--valid-html</b></dt> 
<dd>This mode is identical to --clean-html, except that <b>netrik</b> doesn't pause after loading completes, if only warnings were generated but no real errors were encountered. (i.e. constructs that are discouraged in the standard, but strictly speaking are valid.)</dd> 
<dt><b>--broken-html (default)</b></dt> 
<dd>This mode is identical to --valid-html, except that <b>netrik</b> also doesn't pause if only simple errors with known workaround were encountered, which probably won't disturb layouting. Usage should be avoided if possible. (The file syntax_error.txt or syntax_error.html in the documentation directory (see <b>SEE ALSO</b> below) explains why.)</dd> 
<dt><b>--ignore-broken</b></dt> 
<dd>In this mode no warning is showm for any syntax errors, even if they might cause heavily broken layouting. Don't use!  </dd> 
<dt><b>--debug</b></dt> 
<dd>Before displaying (or dumping) the page, some intermediate layouting stages are shown. (This output is described in the README.) Try it -- it's quite interesting to watch <b>netrik</b> work :-) It can be also useful to find HTML errors in a page, as it dumps the page while loading/parsing it. <br/> (This option is not available if compiled with --disable-debug to ./configure)</dd> 
<dt><b>--warn-unknown</b></dt> 
<dd>Issue a warning when encountering an unknown HTML element or attribute. This is probably only useful for debugging purposes, as there are quite a lot of (legal) HTML facilities <b>netrik</b> doesn't know.</dd> 
<dt><b>--dump</b></dt> 
<dd>Just dump the file given as argument to the screen and quit, instead of starting the pager. (The page is layouted correctly.)</dd> 
<dt><b>--no-proxy</b></dt> 
<dd>Ignore the &quot;http_proxy&quot; and &quot;HTTP_PROXY&quot; environment variables with --builtin-http. (No effect on wget! See below.)</dd> 
<dt><b>--no-builtin-http</b></dt> 
<dd>Use <b><a href="/docs/linux/man/1-wget/">wget</a></b>(1) to retrieve pages from a HTTP server, instead of the builtin HTTP handling code. Note that HTTP redirects in most cases cause relative links in the page to be broken when using wget. The builtin HTTP code seems to work good now; using wget shouldn't be necessary. (FTP pages however are always loaded via wget.)</dd> 
<dt><b>--no-anchor-offset</b></dt> 
<dd>When jumping to an anchor (following a link with a fragment identifier), the page will be scrolled (if possible) so that the anchor will stand just below the screen top. (In the second line, which is the first line in which links can be activated.) By default, the anchor is at about 1/5 of the screen height below the top.</dd> 
<dt><b>--cursor-keys</b></dt> 
<dd>Use the arrow keys to move the cursor, instead of the lynx-like navigation used by default. (This is useful for blind users, as it allows using the &quot;flash cursor&quot; keys found on braille displays.)</dd> 
<dt><b>--xterm</b></dt> 
<dd>Assume the terminal has xterm-like attribute handling. (i.e. needs a workaround to display a bright background color.) <br/> This setting is used automatically if the terminal type ($TERM environment variable) contains the string &quot;xterm&quot;, so you only need to set it manually if you have some other terminal that also needs that workaround or if you have set --console in <b>netrikrc</b>(5) and need to override that. <br/> Note that this workaround works *only* on xterm (and maybe some other terminals), but not on linux console, so you can't just set it categorically!</dd> 
<dt><b>--console</b></dt> 
<dd>Assume the terminal doesn't need and understand the xterm workaround for bright background colors. (See above.)</dd> 
<dt><b>--dark-background</b></dt> 
<dd>Use the color definitions from <i>colors-dark.c</i> (formerly <i>colors.alt.c</i>). A black background will be used (even if the terminal uses a bright background by default!), and a set of foreground colors which look very nice on black backgound. (But would be unusable on bright background.) <br/> This is the default now.</dd> 
<dt><b>--bright-background</b></dt> 
<dd>Use color definitions from <i>colors-bright.c</i> (formerly <i>colors.default.c</i>). The terminal's default colors will be used for background and normal text, and an alternative color scheme suitable for bright background will be used for other text types. <br/> Use this if you have a terminal with bright background (like most xterms), and also want to stick to that in <b>netrik</b>. <br/> Note that this can be used on a terminal with dark background as well; some colors are somewhat hard to read, however.</dd> 
<dt><b>--no-force-colors</b></dt> 
<dd>Use terminal's default colors even with --dark-background, instead of forcing usage of <b>netrik</b>'s default text colors (white on black for normal text). This is useful if you use the default (dark) colors and your terminal has a black background anyways -- forcing the default colors is only a waste of time in this situation.</dd>
</dl>
<p>You can also specify any of these options as default in the netrik config file <i>~/.netrikrc</i>, see <b>netrikrc</b>(5).</p>
 <h2>EXAMPLES</h2>
<dl> 
<dt><b>netrik http://netrik.sourceforge.net/index.html</b></dt> 
<dd>Load the netrik web site and start browsing.</dd> 
<dt><b>netrik sourceforge.net</b></dt> 
<dd>Load a local file named &quot;sourceforge.net&quot; in the current directory, or start browing http://sourceforge.net if no such local file exists.</dd> 
<dt><b>netrik file:///usr/local/share/doc/index.html</b></dt> 
<dd>Start browsing the netrik HTML documentation.</dd> 
<dt><b>ssh me@someshell.invalid cat foo.html|netrik -</b></dt> 
<dd>Load file &quot;foo.html&quot; from your ssh account on someshell.invalid, and display in builtin pager.</dd> 
<dt><b>netrik --dump foo.html</b></dt> 
<dd>Layout and dump the file &quot;foo.html&quot; from current directory.</dd> 
<dt><b>TERM=ansi netrik --dump foo.html &gt;foo.rtext (bourne shell version)</b></dt> 
<dd>Dump (layouted) content of &quot;foo.html&quot; to the file &quot;foo.rtext&quot;, which can be viewed on any ANSI compatible color terminal later. (Using &quot;less -R&quot; for example.)</dd> 
<dt><b>netrik http://foo.invalid/broken.html --dump --debug 2&gt;&amp;1|less -R</b></dt> 
<dd>Examine &quot;http://foo.invalid/broken.html&quot; to find the reason for some HTML error.</dd> 
<dt><b>netrik --broken-html freshmeat.net</b></dt> 
<dd>Start browsing freashmeat.net, don't halt on noncritical HTML errors.</dd> 
<dt><b>netrik --ignore-broken www.cnn.com</b></dt> 
<dd>Start browsing cnn.com, don't halt on *any* HTML errors. (Expect it to look broken, but that's probably not our fault... If you think it is, please file a bug report.)  </dd>
</dl> <h2>PAGER COMMANDS</h2>
<p>Similar to <b><a href="/docs/linux/man/1-vi/">vi</a></b>(1), netrik basically knows two kinds of pager commands. Simple commands (presently all of them are one-letter commands) are executed directly when the corresponding key is pressed. These are all the pager movement commands, plus some more. In the following overview they are represented by just the letter for letter keys, or a symbol of the form &lt;key&gt; for special keys. Upper case letters mean the letter key with &lt;shift&gt;, and letters preceded with '^' mean the letter key with &lt;ctrl&gt;.</p>
<p>The others (presently only two) need to be typed into a command prompt (with <b><a href="/docs/linux/man/3-readline/">readline</a></b>(3) and all), which is activated by pressing ':', and has to be confirmed by &lt;return&gt;. These are indicated by a ':' before the command name. (Just as they are typed...)</p>
 <h3>MOVEMENT (SCROLLING) COMMANDS</h3>
<dl> 
<dt><b>j</b></dt> 
<dd>scroll one line forward</dd> 
<dt><b>k</b></dt> 
<dd>scroll one line backward</dd> 
<dt><b>&lt;del&gt;</b></dt> 
<dd>scroll two lines forward</dd> 
<dt><b>&lt;ins&gt;</b></dt> 
<dd>scroll two lines backward</dd> 
<dt><b>^F</b>,<b>&lt;space&gt;</b></dt> 
<dd>scroll one screen forward</dd> 
<dt><b>^B</b></dt> 
<dd>scroll one screen backward</dd> 
<dt><b>^D</b>,<b>&lt;PgDn&gt;</b></dt> 
<dd>scroll one half screen forward</dd> 
<dt><b>^U</b>,<b>&lt;PgUp&gt;</b></dt> 
<dd>scroll one half screen backward</dd> 
<dt><b>g</b>,<b>&lt;Home&gt;</b></dt> 
<dd>go to page top</dd> 
<dt><b>G</b>,<b>&lt;End&gt;</b></dt> 
<dd>go to page end  </dd>
</dl> <h3>CURSOR MOVEMENT COMMANDS</h3>
<dl> 
<dt><b>^H</b></dt> 
<dd>cursor left</dd> 
<dt><b>^J</b></dt> 
<dd>cursor down</dd> 
<dt><b>^K</b></dt> 
<dd>cursor up</dd> 
<dt><b>^L</b></dt> 
<dd>cursor right  </dd>
</dl> <h3>HYPERLINK COMMANDS</h3>
<dl> 
<dt><b>&lt;return&gt;</b></dt> 
<dd>follow selected link (or manipulate form control)</dd> 
<dt><b>J</b>,<b>&lt;down&gt;</b></dt> 
<dd>go to next link, or scroll one line forward (if no more links on screen)</dd> 
<dt><b>K</b>,<b>&lt;up&gt;</b></dt> 
<dd>go to previous link, or scroll one line backward (if no more links on screen)</dd> 
<dt><b>+</b>,<b>=</b></dt> 
<dd>go to first link on next line, or scroll one line forward (if no more links on screen)</dd> 
<dt><b>-</b></dt> 
<dd>go to first link on previous line, or scroll one line backward (if no more links on screen)</dd> 
<dt><b>^</b>,<b>^A</b></dt> 
<dd>go to first link starting in line</dd> 
<dt><b>0</b></dt> 
<dd>go to first link in line (different from '^' if there is a link wrapped from previous line)</dd> 
<dt><b>$</b>,<b>^E</b></dt> 
<dd>go to last link in line</dd> 
<dt><b>H</b></dt> 
<dd>go to first link on screen</dd> 
<dt><b>L</b></dt> 
<dd>go to last link on screen</dd> 
<dt><b>M</b></dt> 
<dd>go to midmost link (first link in second screen half)</dd> 
<dt><b>&lt;tab&gt;</b></dt> 
<dd>go to next link</dd> 
<dt><b>p</b></dt> 
<dd>go to previous link</dd> 
<dt><b>&lt;bs&gt;</b></dt> 
<dd>go to first link on page</dd> 
<dt><b>l</b></dt> 
<dd>activate links by label  </dd>
</dl> <h3>PAGE HISTORY COMMANDS</h3>
<dl> 
<dt><b>^R</b></dt> 
<dd>reload current page</dd> 
<dt><b>b</b>,<b>&lt;left&gt;</b></dt> 
<dd>back to previous page in history</dd> 
<dt><b>f</b>,<b>&lt;right&gt;</b></dt> 
<dd>forward to next page in history (after 'b')</dd> 
<dt><b>B</b></dt> 
<dd>back to previous site (page before last absolute URL entered/followed)</dd> 
<dt><b>F</b></dt> 
<dd>forward to next site</dd> 
<dt><b>s</b></dt> 
<dd>set page mark</dd> 
<dt><b>S</b></dt> 
<dd>remove page mark</dd> 
<dt><b>r</b></dt> 
<dd>return to previous page in history marked with 's' (or first page)</dd> 
<dt><b>R</b></dt> 
<dd>forward to next page in history marked with 's' (or last page)  </dd>
</dl> <h3>OTHER COMMANDS</h3>
<dl> 
<dt><b>u</b></dt> 
<dd>show link URL</dd> 
<dt><b>U</b></dt> 
<dd>show absolute link target URL</dd> 
<dt><b>c</b></dt> 
<dd>show current page URL</dd> 
<dt><b>:e URL</b></dt> 
<dd>load document &quot;URL&quot; and display it in the pager (URL relative to current page)</dd> 
<dt><b>:E URL</b></dt> 
<dd>load document &quot;URL&quot; and display it in the pager (absolute URL)</dd> 
<dt><b>/</b></dt> 
<dd>search for a string in current page</dd> 
<dt><b>q</b></dt> 
<dd>quit netrik</dd> 
<dt><b>^C </b>(<b>SIGINT</b>)</dt> 
<dd>Interrupt file/HTTP loading (no effect otherwise)</dd> 
<dt><b>^\</b> (<b>SIGQUIT</b>)</dt> 
<dd>Immediately quit netrik unconditionally. (Presently, this signal violently terminates netrik; thus no cleanup takes place... Use only in &quot;emergency&quot;.)  </dd>
</dl> <h2>ENVIRONMENT</h2>
<p><b>http_proxy</b> (the uppercase variant <b>HTTP_PROXY</b> is also recognized, but discouraged) specifies the address of an optional proxy server.</p>
<p><b>TERM</b> specifies a terminal type for which netrik (actually, ncurses) will produce output.</p>
 <h2>EXIT STATUS</h2>
<dl> 
<dt><b>0</b></dt> 
<dd>Normal exit. (Should occur only if explicitly issued 'q' command, or after whole page has been printed with --dump.)</dd> 
<dt><b>1</b></dt> 
<dd>Some condition occurred that prevents netrik from continuing normal operation. This might be a memory allocation error, failure to open some important file etc. Note that it might also indicate some bug in netrik; if the error message printed doesn't seem to make sense (e.g. a memory allocation error when there is plenty of free RAM available), please report that. (See <b>BUGS</b> below.)</dd> 
<dt><b>2</b></dt> 
<dd>Operational error: The user induced an error condition that netrik can't handle gracefully (yet), e.g. trying to follow a relative link where no base URL is available. (On a page loaded from standard input, for example.)</dd> 
<dt><b>100</b></dt> 
<dd>One of the internal sanity checks gave alarm. <b>This is a bug in netrik!</b> Please report it. (See <b>BUGS</b> below.)</dd>
</dl>
<p>Other errors codes shouldn't occur. (Note that error codes above 128 are generated when the program is terminated by a signal, e.g. 139 for SIGSEGV, which usually also indicates a bug, unless the signal was generated by some user action.)</p>
 <h2>CONFORMING TO</h2>
<p>Netrik knows most of HTML 4.01 and XHTML 1.0. There are several facilities it doesn't recognize yet, though; and some things are layouted incorrect. (Especially space handling is totaly broken.)</p>
<p>It doesn't conform to XHTML also for the reason that it only warns about syntax errors (rather than aborting), and some may even slip through altogether.</p>
<p>Note that full standards compliance is not a primary development goal; we may ignore known minor incompatibilities, as long as they do not undermine W3C's standardization efforts, and there is more important work to do...</p>
 <h2>FILES</h2>
<p><i>~/.netrikrc</i>: The netrik configuration file.</p>
 <h2>VERSION</h2>
<p>This manual page documents netrik version 1.16.1.</p>
 <h2>BUGS</h2>
<p>Layouting is so strange that it always looks broken...</p>
<p>Layouting <b>is</b> actually broken. (Wrong space handling.)</p>
<p>HTML syntax error messages are penetrating.</p>
<p>The UI is inconsistent.</p>
<p>Netrik is vaporware.</p>
<p>Netrik has <b>less</b> command line switches than ls ;-)</p>
<p>Please report any other problems you find to &lt;netrik-general@lists.sourceforge.net&gt;. Thanks.</p>
 <h2>AUTHOR</h2>
<p>Netrik was created and is maintained by Olaf D. Buddenhagen AKA antrik (&lt;antrik@users.sf.net&gt;), with major contributions from Patrice Neff, Sören Schulze, and others. (For a full listing of all contributors see AUTHORS in the doc directory, see below.)</p>
<p>This man page was created by Patrice Neff and modified by antrik.</p>
 <h2>SEE ALSO</h2>
<p><b>netrikrc</b>(5)</p>
<p>The <i>README</i> file, and the complete plain text or html documentation (<i>index.txt</i>/<i>index.html</i>) in the doc directory. (The doc directory is usually something like <i>/usr/share/doc/netrik</i> when netrik was installed from a binary package or <i>/usr/local/share/doc/netrik</i> when compiled from source.)</p>
<p>The netrik website at &lt;http://netrik.sourceforge.net&gt;.</p>
<p>The netrik mailing list at &lt;netrik-general@lists.sf.net&gt;; see &lt;http://lists.sourceforge.net/lists/listinfo/netrik-general&gt; for list information.</p>
