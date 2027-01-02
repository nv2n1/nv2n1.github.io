---
title: "apsfilterrc(5)"
name: "apsfilterrc"
section: "5"
letter: "a"
url: "/docs/linux/man/5-apsfilterrc/"
description: "apsfilterrc – configuration file for magic print filter"
---

<p><code>apsfilterrc</code> – configuration file for magic print filter</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>apsfillterrc</code></td> <td></td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>Apsfilterrc</code> is a configuration file for printers controlled by the apsfilter(1) magic filter.</p>
<p>Every apsfilter printer in printcap(5) has an <code>apsfilterrc</code> file of its own.</p>
<p>There is one global apsfilterrc file that controls print characteristics for all printer. The printer-specific <code>apsfilterrc</code> files have preference over the global one.</p>
<p>Reasons for using an <code>apsfilterrc</code> file are if it turns out, that you have to type in some commandline options too often or if an application is unable to parameterize the print command, so that you have to hardcode the print characteristic for such dumb applications.</p>
<p>An enhancement to this concept are user-specific config files, that have preference over the global and the printer-specific config file. This allows configuration of print characteristics on a per-user basis.</p>
<p>You should make use of user-specific config files instead of using the deprecated USE_USER_CODE variable, which compromises system security and is only an option on a single-user machine, see below.</p> <h3>Capabilities</h3>
<dl> 
<dt><code>QUALITY</code></dt> 
<dd>Select print quality (draft, lo|low, med|medium, hi|high, photo).</dd> 
<dt><code>SWEEP</code></dt> 
<dd>Print uni- or bidirectional (uni, bi).</dd> 
<dt><code>MEDIA</code></dt> 
<dd>Select paper type (plain, coated, glossy, premium, trans).</dd> 
<dt><code>COLOR</code></dt> 
<dd>Select color mode (color|colour, gray|grey, mono).</dd> 
<dt><code>METHOD</code></dt> 
<dd>Choose apsfilters method of data processing (auto, ascii, raw). Automatic file type recognition and automatic conversion to Postscript is apsfilters default processing method. If you want to print mostly files `as is', you can set the default to 'raw', this disables any kind of file type recognition and conversion. If you want to print mostly everything as ASCII text, then you can set this option to 'ascii'.</dd> 
<dt><code>PAPERSIZE</code></dt> 
<dd>Set the default paper size (a3, a4, legal, ledger, tabloid).</dd> 
<dt><code>ASCII_FILTER</code></dt> 
<dd>Text file filter to use, when printing ASCII documents (a2ps, mpage, enscript, recode).</dd> 
<dt><code>PAPERTRAY</code></dt> 
<dd>Paper feed tray number (tray0...tray9).</dd> 
<dt><code>PRETTY_PRINTING</code></dt> 
<dd>a2ps highlight level for pretty-printing when using a2ps or enscript as ascii filter (0, 1, 2). See also ASCII_FILTER.</dd> 
<dt><code>ASCII_HEADER</code></dt> 
<dd>Whether you want headers in your text prints when using a2ps, mpage or enscript as ascii filter (header, noheader).</dd> 
<dt><code>ASCII_BORDER</code></dt> 
<dd>Whether you want borders in your text prints when using a2ps, mpage or enscript as ascii filter (border, noborder).</dd> 
<dt><code>PS_NUP|ASCII_PPS</code></dt> 
<dd>Pages per sheet (1pps, 2pps, 4pps, 8pps).</dd> 
<dt><code>LANDSCAPE|ASCII_LANDSCAPE</code></dt> 
<dd>Paper orientation (landscape, portrait).</dd> 
<dt><code>PS_BOOK</code></dt> 
<dd>Output pages in &quot;book&quot; format, implies commandline options &quot;2pps,duplex,shortbind&quot;. Related options: PS_NUP, ASCII_PPS, DUPLEX, BINDING.</dd> 
<dt><code>DUPLEX</code></dt> 
<dd>Whether to use duplex mode or not (duplex, simplex).</dd> 
<dt><code>BINDING</code></dt> 
<dd>Paper binding edge (shortbind, longbind).</dd> 
<dt><code>COPIES</code></dt> 
<dd>Number of copies (copies=N).</dd> 
<dt><code>USE_USER_CODE</code></dt> 
<dd>Enabling this option is a big potential security hole !!! If you don't understand this, DO NOT USE IT. It makes user manageable <code>apsfilterrc</code> files possible which will be sourced (included/executed) during runtime of a printjob under the permissions of the calling process (lpd). This option is only valid for typical &quot;single-user&quot; systems, where a user wants direct access to an apsfilterrc without having to become root to make changes. A more conveniant way on a multi-user system, where security is an issue, is that a system administrator creates user-specific <code>apsfilterrc</code> files. Additional informations can be found in the apsfilter handbook and in the apsfilterrc file together with some examples.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt>/etc/apsfilter/apsfilterrc</dt> 
<dd>apsfilter <i>global</i> config file, settings are overwriteable by more specific printer config files, see below.</dd> 
<dt>/etc/apsfilter/QUEUE/apsfilterrc</dt> 
<dd>apsfilter config file on a <i>per printer queue</i> basis. This file has preference over the global config file.</dd> 
<dt>/etc/apsfilter/QUEUE/apsfilterrc.USER</dt> 
<dd>apsfilter config file on a <i>per user</i> basis (per print queue). This file has preference over the global and the printer queue specific config file.</dd> 
<dt>$HOME/.apsfilter/apsfilterrc.QUEUE</dt> 
<dd>A <i>user defineable</i> config file on a per printer queue basis. This file has preference over the global, the printer queue specific and the central per user config file, which is administered by a system administrator. Enabling this has a deep impact on your systems security, <i>should NOT be used,</i> especially on multi-user systems and is therefore <i>disabled by default.</i> See comments to USE_USER_CODE variable.</dd>
</dl> <h2>SEE ALSO</h2>
<p>apsfilter(1), printcap(5)</p> <h2>BUGS</h2>
<p>See apsfilter software center - <code>http://www.apsfilter.org/</code> - for new versions, bugfixes and known bugs.</p>
<p>Please use the new tool apsfilter-bug(1) to release bug- or problem reports. It automatically presents you a <code>form</code> in an editor window which asks you some standard questions. If you save and quit the editor session, then this report is sent automatically via <code>e-mail</code> to the proper apsfilter mailinglist.</p>
<p>If apsfilter fails to print something or prints it in a way you wouldn't expect and you want to report an apsfilter error then please save the debugging output of one print session using the new aps2file(1) utility by typing <code>aps2file -D -Z options file &gt; /dev/null 2&gt; file.debug</code> and including the debugging output in the file <code>file.debug</code> into the edit session of the <code>apsfilter-bug</code> utility, so that it is included into the mail to the apsfilter mailinglist.</p>
<p>Please note that you need to run /bin/sh (Bourne Shell), bash or a compatible shell, so that the above mentioned output redirection works. Under C-shell (/bin/csh) or tcsh it would't work. If you don't know, then simply make sure you use the Bournce shell by typing <code>/bin/sh</code> or <code>bash</code>, then you should have no problems with redirection of <code>stdout</code> and <code>stderr</code> (&gt; /dev/null 2&gt; file.debug).</p> <h2>DOCUMENTATION</h2>
<p>See official apsfilter homepage</p>
<dl> 
<dt>http://www.apsfilter.org/handbook.html</dt> 
<dd>Apsfilter Handbook including the Frequently Asked Questions (FAQ)</dd>
</dl> <h2>USER FORUM</h2>
<p>Please send questions to the official apsfilter help channel <code>apsfilter-help@apsfilter.org</code>. The above section <code>BUGS</code> and the file <code>HOWTO-BUGREPORTS</code> tells you how to report bugs. If you want to know how to troubleshoot your apsfilter installation, please read the manpage aps2file(1) and apsfilter-bug(1) as well as the <code>Apsfilter Handbook</code> carefully.</p> <h2>HISTORY</h2>
<p><code>Apsfilter</code> developement started in 1994.</p>
<p>The <code>apsfilterrc</code> file on a &quot;per printer queue&quot; basis appeared in apsfilter 5.4.0.</p>
