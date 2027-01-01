---

title: "urlview(1)"
name: "urlview"
section: "1"
letter: "u"
url: "/docs/linux/man/1-urlview/"
description: "urlview – extract URLs, launch associated program"
---

<p><code>urlview</code> – extract URLs, launch associated program</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>urlview</code></td> <td>[<code>-</code><var>line</var>] [<var>file</var>]…</td> </tr>
</table><h2>DESCRIPTION</h2>
<p>Scans each <var>file</var> (standard input stream if &quot;<b>-</b>&quot;, the default) for URLs, then shows them in a <a href="/docs/linux/man/3-curses/">curses</a>(3) menu. (If the standard output stream is not a teletype: writes them, one per line, thereto.)</p>
<p>The menu allows viewing, searching, editing, and opening the URLs in the appropriate program. <br/> URLs are shown in order, but multiple instances of the same URL are deduplicated case-insensitively!</p>
<p>If <code>-</code><var>line</var> is given, where <var>line</var> is a decimal integer, then the first URL at or following that line is selected automatically, instead of the first.</p> <h3>Bindings</h3>
<dl> 
<dt>↓, <b>j</b>, Scroll down</dt> 
<dd>Select next URL.</dd> 
<dt>↑, <b>k</b>, Scroll up</dt> 
<dd>Select previous URL.</dd> 
<dt><b>e</b></dt> 
<dd>Edit selected URL, confirm with ↵.</dd> 
<dt><b>↵</b>, <b>␣</b></dt> 
<dd>If <var>EDIT</var> is <b>yes</b>: run <b>e</b>. Then open selected URL with <var>COMMAND</var> or $<code>BROWSER</code>.</dd> 
<dt>Mouse button 1</dt> 
<dd>Select the URL under the cursor, then <b>↵</b>.</dd> 
<dt>[<b>0</b>-<b>9</b>]…</dt> 
<dd>Jump to numbered URL, confirm with ↵. URLs are numbered from <i>1</i>.</dd> 
<dt><b>y</b></dt> 
<dd>Copy selected URL to <var>XSELECTION</var> with <a href="/docs/linux/man/1-xclip/">xclip</a>(1)/xsel(1)/wl-copy(1).</dd> 
<dt>Mouse button 3</dt> 
<dd>Select the URL under the cursor, then <b>y</b>.</dd> 
<dt>Home, <b>=</b></dt> 
<dd>Select first URL.</dd> 
<dt>End, <b>*</b>, <b>G</b></dt> 
<dd>Select last URL.</dd> 
<dt>Page Down, <b>^F</b></dt> 
<dd>Next page.</dd> 
<dt>Page Up, <b>^B</b></dt> 
<dd>Previous page.</dd> 
<dt><b>/</b></dt> 
<dd>Enter regex to search URLs forward by; confirm with ↵.</dd> 
<dt><b>?</b></dt> 
<dd>Enter regex to search URLs backward by; confirm with ↵.</dd> 
<dt><b>n</b></dt> 
<dd>Search URLs forward with saved search (prompt if none).</dd> 
<dt><b>N</b></dt> 
<dd>Search URLs backward with saved search (prompt if none).</dd> 
<dt><b>^L</b>, <b>^G</b></dt> 
<dd>Redraw screen.</dd> 
<dt><b>q</b>, <b>x</b>, <b>h</b></dt> 
<dd>Exit.</dd>
</dl>
<p>Full <a href="/docs/linux/man/1-mutt/">mutt</a>(1)-style line editing is supported (incl. <b>^I</b> (Tab) to erase to end of line). During entry, <b>^G</b> cancels.</p> <h2>ENVIRONMENT</h2>
<dl> 
<dt><code>BROWSER</code></dt> 
<dd>Overrides the built-in default for <var>COMMAND</var> if not specified in Configuration,</dd> 
<dt><code>URLVIEW_DEBUG</code></dt> 
<dd>Behave as-if the standard output stream weren't a teletype.</dd>
</dl> <h2>FILES</h2>
<p>The first extant of ~/.urlview, /etc/urlview/system.urlview is read. In this case, the defaults may be overridden through a simple line-based &quot;<var>setting</var> whitespace <var>value</var>&quot; format. Empty lines and lines starting with ‘<b>#</b>’es are ignored.</p> <h3>Configuration</h3>
<dl> 
<dt><code>REGEXP</code> <var>ere</var></dt> 
<dd>Use the specified case-insensitive extended regular expression to match URLs. &quot;<b>\n</b>&quot;, &quot;<b>\r</b>&quot;, &quot;<b>\t</b>&quot;, and &quot;<b>\f</b>&quot; are replaced with the new-line, the carriage return, the horizontal tab, and the form feed, respectively. The default is: <pre>((http|https|ftp|gopher|gemini|mailto):(//)?[^ &lt;&gt;&quot;\t]*|(www|ftp)[0-9]?\.[-a-z0-9.]+)[^ .,;\t\n\r&lt;&quot;&gt;\):]?[^, &lt;&gt;&quot;\t]*[^ .,;\t\n\r&lt;&quot;&gt;\):]
    </pre>  </dd> 
<dt><code>COMMAND</code> <var>prog</var></dt> 
<dd>Run shell <var>prog</var>ram, subject to <code>VIA</code>, when an URL is opened. <br/> <var>prog</var> may contain multiple programs, delimited by ‘<b>:</b>’s; they are tried in order until one exits <b>0</b>. <br/> Shadows $<code>BROWSER</code>. Defaults to &quot;<code>/etc/urlview/url_handler.sh</code>&quot;.</dd> 
<dt><code>VIA</code> <b>argument</b></dt> 
<dd>Run <var>prog</var>, followed by a space and the quoted URL. If <var>prog</var> contains &quot;<b>%s</b>&quot;, that is instead replaced with the quoted URL. <br/> This may leave the URL visible in to other users in /proc. This is the default.</dd> 
<dt><code>VIA</code> <b>environment</b></dt> 
<dd>Set the <code>URL</code> environment variable to the URL, then run <var>prog</var> verbatim.</dd> 
<dt><code>VIA</code> <b>pipe</b></dt> 
<dd>Run <var>prog</var> verbatim with a line containing the URL piped via the standard input stream.  </dd> 
<dt>These two are only useful with <var>VIA</var>=<b>argument</b>:</dt> <dd style="width: auto;"> </dd> 
<dt><code>BROWSER</code></dt> 
<dd>Unshadows $<code>BROWSER</code> even if <var>COMMAND</var> is set.</dd> 
<dt><code>EXPERT</code></dt> 
<dd>Allows <code>'</code>s in <var>COMMAND</var>: the URL to be opened is substituted as a quoted word using <code>'</code>. If <var>prog</var> is, for example &quot;<code>w3m</code> <code>'%s'</code> <code>-N</code>&quot;, this would defeat this quoting, and <i>run the URL as code</i>. If you're sure your <var>prog</var>s don't quote the URL — for example &quot;<code>lynx</code> <code>%s</code> <code>-cookie_file</code><code>='/tmp/lynx cookies'</code>&quot; — it's safe to enable <var>EXPERT</var>.  </dd> 
<dt><code>EDIT</code> <b>no</b>|<b>yes</b></dt> 
<dd>Edit the selected URL before opening it. The default is <b>no</b>.</dd> 
<dt><code>WRAP</code> <b>no</b>|<b>yes</b></dt> 
<dd>When at the last URL, allow ↓ to go to the first, and vice versa. The default is <b>no</b>.</dd> 
<dt><code>MOUSE</code> <b>yes</b>|<b>no</b></dt> 
<dd>Enable mouse support. The default is <b>yes</b>.</dd> 
<dt><code>XSELECTION</code> <var>buf</var></dt> 
<dd><b>y</b>ank (copy) to <var>buf</var>. If $<code>WAYLAND_DISPLAY</code> is set, selects between <code>wl-copy</code> <code>-p</code> if &quot;<b>primary</b>&quot; and <code>wl-copy</code> (clipboard) if anything else. If $<code>DISPLAY</code> is set, given to <code>xclip</code> <code>-selection</code> <var>buf</var> or <code>xsel</code> <code>--</code><var>buf</var> directly (so the domain is likely <b>primary</b>|<b>secondary</b>|<b>clipboard</b>). The default is <b>primary</b>.</dd>
</dl>
<p><b>yes</b>, <b>no</b>, <b>argument</b>, <b>environment</b>, and <b>pipe</b> are case-insensitive.</p> <h2>EXIT STATUS</h2>
<p><b>1</b> if no URLs were found, the effective <var>COMMAND</var> contained a <code>'</code> and <var>EXPERT</var> wasn't enabled with <var>VIA</var>=<b>argument</b>. <var>WRAP</var>/<var>EDIT</var>/<var>MOUSE</var>/<var>VIA</var> received an invalid value, <var>ere</var> isn't a valid ERE, an unknown <var>setting</var> was specified, or a <var>file</var> couldn't be opened.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-mutt/">mutt</a>(1), wl-copy(1), <a href="/docs/linux/man/1-xclip/">xclip</a>(1), xsel(1), <a href="/docs/linux/man/3-curses/">curses</a>(3), <a href="/docs/linux/man/7-regex/">regex</a>(7), <a href="/docs/linux/man/7-url/">url</a>(7)</p>
