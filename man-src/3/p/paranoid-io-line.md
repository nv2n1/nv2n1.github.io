---
title: "Paranoid::IO::Line(3)"
name: "paranoid-io-line"
section: "3"
letter: "p"
url: "/docs/linux/man/3-paranoid-io-line/"
description: "Paranoid::IO::Line – Paranoid Line-based I/O functions"
---

<p>Paranoid::IO::Line – Paranoid Line-based I/O functions</p> <h2>VERSION</h2>
<p>$Id: lib/Paranoid/IO/Line.pm, 2.10 2022/03/08 00:01:04 acorliss Exp $</p> <h2>SYNOPSIS</h2>
<pre><code>  use Paranoid::IO::Line;
  PIOMAXLNSIZE = 4096;
  $nlines = sip($filename, @lines);
  $nlines = sip($filename, @lines, 1);
  $nlines = tailf($filename, @lines);
  $nlines = tailf($filename, @lines, 1);
  $nlines = tailf($filename, @lines, 1, -100);
  piolClose($filename);
  $nlines = slurp($filename, @lines);
  # Non-locking variants
  $nlines = nlsip($filename, @lines);
  $nlines = nltailf($filename, @lines);
  $nlines = nlslurp($filename, @lines);</code></pre><h2>DESCRIPTION</h2>
<p>This module extends and leverages Paranoid::IO's capabilities with an eye towards line-based text files, such as log files. It does so while maintaining a paranoid stance towards I/O. For that reason the functions here only work on limited chunks of data at a time, both in terms of maximum memory kept in memory at a time and the maximum record length. Paranoid::IO provides <i>PIOMAXFSIZE</i> which controls the former, but this module provides <i>PIOMAXLNSIZE</i> which controls the latter.</p>
<p>Even with the paranoid slant of these functions they should really be treated as convenience functions which can simplify higher level code without incurring any significant risk to the developer or system. They inherit not only opportunistic I/O but platform-agnostic record separators via internal use of <i>pchomp</i> from Paranoid::Input.</p>
<p><b>NOTE:</b> while this does build off the foundation provided by Paranoid::IO it is important to note that you should not work on the same files using :&lt;Paranoid::IO&gt;'s functions while also using the functions in this module. While the former works from raw I/O the latter has to manage buffers in order to identify record boundaries. If you were to, say, <i>sip</i> from a file, then <i>pread</i> or <i>pseek</i> elsewhere it would render those buffers not only useless, but corrupt. This is important to note since the functions here do leverage the file handle caching features provided by <i>popen</i>.</p>
<p>It should also be noted that since we're anticipating line-based records we expect every line, even the last line in a file, to be properly terminated with a record separator (new line sequence).</p>
<p>As with all Paranoid modules string descriptions of errors can be retrieved from Paranoid::ERROR as they occur.</p> <h2>IMPORT LISTS</h2>
<p>This module exports the following symbols by default:</p>

<pre>    sip nlsip tailf nltailf slurp nlslurp piolClose
</pre>
<p>The following specialized import lists also exist:</p>

<pre>    List        Members
    --------------------------------------------------------
    all         @defaults PIOMAXLNSIZE
</pre> <h2>SUBROUTINES/METHODS</h2> <h3>PIOMAXLNSIZE</h3>
<p>The valute returned/set by this lvalue function is the maximum line length supported by functions like <b>sip</b> (documented below). Unless explicitly set this defaults to 2KB. Any lines found which exceed this are discarded.</p> <h3>sip</h3>
<pre>    $nlines = sip($filename, @lines);
    $nlines = sip($filename, @lines, 1);
</pre>
<p>This function allows you to read a text file into memory in chunks, the lines of which are placed into the passed array reference. The chunks are read in at up to PIOMAXFSIZE in size at a time. File locking is used and autochomping is also supported.</p>
<p>This returns the number of lines extracted or boolean false if any errors occurred, such as lines exceeding <i>PIOMAXLNSIZE</i> or other I/O errors. If there were no errors but also no content it will return <b>0 but true</b>, which will satisfy boolean tests.</p>
<p>The passed array is always purged prior to execution. This can potentially help differentiate types of errors:</p>

<pre>    $nlines = sip($filename, @lines);
    warn &quot;successfully extracted lines&quot; 
        if $nlines and scalar @lines;
    warn &quot;no errors, but no lines&quot; 
        if $nlines and ! scalar @lines;
    warn &quot;line length exceeded on some lines&quot; 
        if !$nlines and scalar @lines;
    warn &quot;I/O errors or all lines exceeded line length&quot; 
        if !$nlines and ! scalar @lines;
</pre>
<p>Typically, if all one cares about is extracting good lines and discarding bad ones all you need is:</p>

<pre>    warn &quot;good to go&quot; if scalar @lines or $nlines;
 
    # or, more likely:
    if (@lines) {
        # process input...
    }
</pre>
<p><b>NOTE:</b> <i>sip</i> does try to check the file stat with every call. This allows us to automatically flush buffers and reopen files in the event that the file you're sipping from was truncated, deleted, or overwritten.</p>
<p>The third argument is a boolean option which controls whether lines are automatically chomped or not. It defaults to not.</p> <h3>nlsip</h3>
<pre>    $nlines = nlsip($filename, @lines);
    $nlines = nlsip($filename, @lines, 1);
</pre>
<p>A very thin wrapper for <i>sip</i> that disables file locking.</p> <h3>tailf</h3>
<pre>    $nlines = tailf($filename, @lines);
    $nlines = tailf($filename, @lines, 1);
    $nlines = tailf($filename, @lines, 1, -100);
</pre>
<p>The only difference between this function and <b>sip</b> is that tailf opens the file and immediately seeks to the end. If an optional fourth argument is passed it will seek backwards to extract and return that number of lines (if possible). Depending on the number passed one must be prepared for enough memory to be allocated to store <b>PIOMAXLNSIZE</b> * that number. If no number is specified it is assumed to be <b>-10</b>. Specifying this argument on a file already opened by <i>sip</i> or <i>tailf</i> will have no effect.</p>
<p>Return values are identical to <i>sip</i>.</p> <h3>nltailf</h3>
<pre>    $nlines = nltailf($filename, @lines);
    $nlines = nltailf($filename, @lines, -100);
    $nlines = nltailf($filename, @lines, -100, 1);
</pre>
<p>A very thin wrapper for <i>tailf</i> that disables file locking.</p> <h3>slurp</h3>
<pre>  $nlines = slurp($filename, @lines);
  $nlines = slurp($filename, @lines, 1);
</pre>
<p>This function is essentially another wrapper for <i>sip</i>, but with some different behavior. While <i>sip</i> was written from the expectation that the developer would be either working on chunks from a very large file or a file that may grow while being accessed. <i>slurp</i>, on the other hand, expects to work exclusively on small files that can safely fit into memory. It also sees no need to cache file handles since all operations will subsequently be done in memory.</p>
<p>Files with slurp are explicitly closed after the read. All the normal safeguards apply: <i>PIOMAXFSIZE</i> is the largest amount of data that will be read into memory, and all lines must be within <i>PIOMAXLNSIZE</i>.</p>
<p>The third argument is a boolean option which controls whether lines are automatically chomped or not. It defaults to not.</p> <h3>nlslurp</h3>
<pre>  $nlines = nlslurp($filename, @lines);
  $nlines = nlslurp($filename, @lines, 1);
</pre>
<p>A very thin wrapper for <i>slurp</i> that disables file locking.</p> <h3>piolClose</h3>
<pre>  $rv = piolClose($filename);
</pre>
<p>This closes all file handles and deletes any existing buffers. Works indiscriminatley and returns the exit value of <i>pclose</i>.</p> <h2>DEPENDENCIES</h2>
<dl> 
<dt>o</dt> 
<dd>Fcntl</dd> 
<dt>o</dt> 
<dd>Paranoid</dd> 
<dt>o</dt> 
<dd>Paranoid::Debug</dd> 
<dt>o</dt> 
<dd>Paranoid::Input</dd> 
<dt>o</dt> 
<dd>Paranoid::IO</dd>
</dl> <h2>BUGS AND LIMITATIONS</h2>
<p>While all of these functions will just as happily accept file handles as well as file names doing will almost certainly cause any number of bugs. Beyond the inherited Paranoid::IO issues (like not getting the fork-safe features for any file handle opened directly by the developer) there are other issues. Buffers, for instance, can only be managed by one consistent name, there is no way to correlate them and make them interchangeable. There are other subtleties as well, but there is no need to detail them all.</p>
<p>Suffice it to say that when using this module one should only use file names, and use them consistently.</p> <h2>AUTHOR</h2>
<p>Arthur Corliss (corliss@digitalmages.com)</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This software is free software. Similar to Perl, you can redistribute it and/or modify it under the terms of either:</p>

<pre>  a)     the GNU General Public License
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt; as published by the 
         Free Software Foundation &lt;http://www.fsf.org/&gt;; either version 1
         &lt;https://www.gnu.org/licenses/gpl-1.0.html&gt;, or any later version
         &lt;https://www.gnu.org/licenses/license-list.html#GNUGPL&gt;, or
  b)     the Artistic License 2.0
         &lt;https://opensource.org/licenses/Artistic-2.0&gt;,
</pre>
<p>subject to the following additional term: No trademark rights to &quot;Paranoid&quot; have been or are conveyed under any of the above licenses. However, &quot;Paranoid&quot; may be used fairly to describe this unmodified software, in good faith, but not as a trademark.</p>
<p>(c) 2005 - 2020, Arthur Corliss (corliss@digitalmages.com) (tm) 2008 - 2020, Paranoid Inc. (www.paranoid.com)</p>
