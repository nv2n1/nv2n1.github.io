---
title: "cha-troubleshooting(7)"
name: "cha-troubleshooting"
section: "7"
letter: "c"
url: "/docs/linux/man/7-cha-troubleshooting/"
description: "cha-troubleshooting"
---

<h2>Troubleshooting Chawan</h2>
<p>This document lists common problems you may run into when using Chawan.</p>
<p>If you encounter a problem not described in this document, please open a ticket at <a href="https://todo.sr.ht/~bptato/chawan">https://todo.sr.ht/~bptato/chawan</a>.</p> <h3>It doesn’t compile?</h3>
<p>Please open a ticket. Don’t forget to include the compilation error, and your operating system (and its version).</p> <h3>It crashes?</h3>
<p>Please open a ticket that describes how to reproduce the crash. Don’t forget to include the error message you see after your buffer disappeared.</p>
<p>If you don’t see an error message, try: cha example.org -o start.console-buffer=false 2&gt;err.log. Then check the contents of err.log after the crash.</p>
<p>If you <i>still</i> don’t see an error message, no problem, just report that you couldn’t get an error message.</p> <h3>I can’t select/copy text with my mouse?</h3>
<p>Right click -&gt; select text, then right click -&gt; copy selection. (You can also double click and drag the mouse to the left/right to select.)</p>
<p>If Chawan complains about xsel, either install it or edit external.copy-cmd and external.paste-cmd to your liking.</p>
<p>You can also disable mouse tracking temporarily by holding down shift, or permanently by setting in config.toml:</p>
<dl> 
 
<dd> <pre><b>[input]</b>
use-mouse = false
    </pre> </dd>
</dl> <h3>I was promised images but I see nothing?</h3>
<p>The most common reason is that you didn’t add following to config.toml:</p>
<dl> 
 
<dd> <pre><b>[buffer]</b>
images = true
    </pre> </dd>
</dl>
<p>The second most common reason is that your terminal supports neither Sixel nor Kitty images.</p>
<p>Other reasons are enumerated <b>cha-image</b>(7).</p> <h3>Why do I get strange/incorrect/ugly colors?</h3>
<p>By default, Chawan’s display capabilities are limited to what your terminal reports. In particular:</p>
<ul> <li>If the $COLORTERM environment variable is not set, it may fall back to 8-bit or ANSI colors. Make sure you export it as COLORTERM=truecolor.</li> <li>If it does not respond to querying the background color, then Chawan’s color contrast correction will likely malfunction. You can correct this using the display.default-background-color and display.default-foreground-color options.</li>
</ul>
<p>See the <i>Display</i> section in <b>cha-config</b>(5) for details.</p> <h3>I set my $PAGER to cha and now man pages are unreadable.</h3>
<p>Most man implementations print formatted manual pages by default, which Chawan <i>can</i> parse if they are passed through standard input.</p>
<p>Unfortunately, mandoc passes us the formatted document as a <i>file</i>, which Chawan reasonably interprets as plain text without formatting.</p>
<p>At this point, you have two options:</p>
<ul> <li>export PAGER='cha -T text/x-ansi' and see that man suddenly works as expected.</li> <li>alias man=mancha and see that man suddenly works better than expected.</li>
</ul>
<p>Ideally you should do both, to deal with cases like git help which shells out to man directly.</p>
<p>There is still one problem with this solution: some programs will try to call $PAGER without shell expansion, breaking the -T text/x-ansi trick. To fix this, put a script somewhere in your PATH:</p>
<dl> 
 
<dd> <pre><i>#!/bin/sh</i>
exec cha -T text/x-ansi &quot;$@&quot;
    </pre> </dd>
</dl>
<p>and export PAGER=pcha (or whatever you named the script).</p> <h3>How do I view text files with wrapping?</h3>
<p>By default, Chawan does not automatically wrap text files, which makes viewing plain text files that were not wrapped by its authors uncomfortable.</p>
<p>A workaround is to add this to your config’s [page] section:</p>
<dl> 
 
<dd> <pre>'SPC f' = &quot;pager.externFilterSource('fmt')&quot;
    </pre> </dd>
</dl>
<p>and then type &lt;space&gt; f to view a wrapped version of the current text file. (This assumes your system has an fmt program - if not, fold -s may be an alternative.)</p>
<p>To always automatically wrap, you can add this to your user style:</p>
<dl> 
 
<dd> <pre>plaintext { <b>white-space</b>: pre-wrap }
    </pre> </dd>
</dl>
<p>To do the same for HTML and ANSI text, use plaintext, pre.</p> <h3>Why does $WEBSITE look awful?</h3>
<p>Usually, this is because it uses some CSS features that are not yet implemented in Chawan. The most common offender is grid.</p>
<p>There are three ways of dealing with this:</p>
<dl> 
<dt>1.</dt> 
<dd>If the website’s contents are mostly text, install <a href="https://github.com/eafer/rdrview">rdrview</a>. Then bind the following command to a key of your choice in the config (e.g. &lt;space&gt; r):</dd>
</dl> <p>' r' = &quot;pager.externFilterSource('rdrview -Hu \&quot;$CHA_URL\&quot;')&quot;</p>
<p>This does not fix the core problem, but will significantly improve your reading experience anyway.</p> <dl> 
<dt>2.</dt> 
<dd>Complain <a href="https://todo.sr.ht/~bptato/chawan">here</a>, and wait until the problem goes away. It helps if you can reduce the issue to a minimal reproducible example (ideally a small HTML fragment.)</dd> 
<dt>3.</dt> 
<dd>Write a patch to fix the problem, and send it <a href="https://lists.sr.ht/~bptato/chawan-devel">here</a>.</dd>
</dl> <h3>$WEBSITE’s interactive features don’t work!</h3>
<p>Some potential fixes:</p>
<ul> <li>Logging in to websites requires cookies. Some websites also require cookie sharing across domains. For security reasons, Chawan does not allow any of this by default, so you will have to fiddle with siteconf to fix it. See the <i>Siteconf</i> section in <b>cha-config</b>(5) for details.</li> <li>Set the referer-from siteconf value to true; this will cause Chawan to send a Referer header when navigating to other URLs from the target URL.</li> <li>Enable JavaScript. If something broke, type M-c M-c to check the browser console, then follow step 3. of the previous answer.</li>
</ul> <h3>Text areas discard my edits when I type C-c in my editor!</h3>
<p>This is a bug in your shell: <a href="https://people.freebsd.org/~cracauer/homepage-mirror/sigint.html">https://people.freebsd.org/~cracauer/homepage-mirror/sigint.html</a></p>
<p>When Chawan runs an external text editor, it simply passes the $EDITOR command to the shell, and then examines its <i>wait</i> <i>status</i> to determine if your editor exited gracefully. This works if either the editor never receives a signal, or your shell implements WCE.</p>
<p>However, if the editor (e.g. nvi) catches SIGINT on C-c, and the shell reports that the program was killed by a signal (WUE), then Chawan will discard your changes (as it believes that the program has crashed).</p>
<p>The easiest workaround is to remove the shell from the equation using exec:</p>
<dl> 
 
<dd> <pre>[external]
editor = 'exec vi +%d'
    </pre> </dd>
</dl> <h3>When I open Chawan from aerc, it prints garbage in the search field!</h3>
<p>This should be fixed in the latest aerc version. Please update aerc.</p> <h3>See also</h3>
<p><b>cha</b>(1)</p>
