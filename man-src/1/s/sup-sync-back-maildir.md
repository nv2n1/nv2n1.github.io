---
title: "sup-sync-back-maildir(1)"
name: "sup-sync-back-maildir"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sup-sync-back-maildir/"
description: "sup-sync-back-maildir – Export Xapian entries to Maildir sources on disk"
---

<p>sup-sync-back-maildir – Export Xapian entries to Maildir sources on disk</p> <h2>SYNOPSIS</h2>
<pre><code>sup-sync-back-maildir [options] [source uri...]</code></pre><h2>DESCRIPTION</h2>
<p>This script parses the Xapian entries for a given Maildir source and renames (changes maildir flags) e-mail files on disk according to the labels stored in the index. It will export all the changes you made in Sup to your Maildirs so that they can be propagated to your IMAP server with e.g. offlineimap.</p>
<p>The script also merges some Maildir flags into Sup such as R (replied) and P (passed, forwarded), for instance suppose you have an e-mail file like this: foo_bar:2,FRS (flags are favorite, replied, seen) and its Xapian entry has labels 'starred', the merge operation will add the 'replied' label to the Xapian entry.</p>
<p>If you choose not to merge (-m) you will lose information ('replied'), and in the previous example the file will be renamed to foo_bar:2,FS.</p>
<p>Running this script is <i>strongly</i> recommended when setting the &quot;sync_back_to_maildir&quot; option from false to true in config.yaml or changing the &quot;sync_back&quot; flag to true for a source in sources.yaml.</p>
<p>If no source is given, the default behavior is to sync back all Maildir sources marked as usual and that have not disabled sync back using the configuration parameter sync_back = false in sources.yaml.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-n, --no-confirm</b></dt> 
<dd>Don't ask for confirmation before synchronizing</dd>
</dl>

<dl> 
<dt><b>-m, --no-merge</b></dt> 
<dd>Don't merge new supported Maildir flags (R and P)</dd>
</dl>

<dl> 
<dt><b>-l, --list-sources</b></dt> 
<dd>List your Maildir sources and exit</dd>
</dl>

<dl> 
<dt><b>-u, --unusual-sources-too</b></dt> 
<dd>Sync unusual sources too if no specific source information is given</dd>
</dl>

<dl> 
<dt><b>--version</b></dt> 
<dd>Print version and exit</dd>
</dl>

<dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show brief help message</dd>
</dl>
 <h2>FILES</h2>
<dl> 
<dt><b>$HOME/.sup/sources.yaml</b></dt> 
<dd>Configuration file for Sup mail sources</dd>
</dl>
 <h2>SEE ALSO</h2>
<p>sup(1), sup-add(1), sup-config(1), sup-dump(1), sup-sync(1), sup-tweak-labels(1)</p> <h2>REPORTING BUGS</h2>
<p>You are welcome to submit bug reports to the Sup issue tracker, located at</p>
<p>&lt;https://github.com/sup-heliotrope/sup/issues&gt;</p> <h2>CONTACT INFORMATION</h2>
<dl> 
<dt><b>The Sup web page:</b></dt> 
<dd>&lt;http://supmua.org/&gt;</dd>
</dl>

<dl> 
<dt><b>Code repository:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup Wiki:</b></dt> 
<dd>&lt;https://github.com/sup-heliotrope/sup/wiki/&gt;</dd>
</dl>

<dl> 
<dt><b>Sup IRC channel:</b></dt> 
<dd>#sup @ freenode.net</dd>
</dl>

<dl> 
<dt><b>Mailing list:</b></dt> 
<dd>supmua@googlegroups.com</dd>
</dl> <p>supmua+subscribe@googlegroups.com</p>
<p>Archives: &lt;https://groups.google.com/d/forum/supmua/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2006-2009 William Morgan &lt;mworgan-sup@masanjin.net&gt;</p>
<p>Copyright @ 2013-2014 Sup developers</p>
<p>Permission is granted to copy and distribute this manual under the terms of the GNU General Public License; either version 2 or (at your option) any later version.</p> <h2>AUTHORS</h2>
<p>Sup was originally written by William Morgan &lt;wmorgan-sup@masanjin.net&gt; and is now developed and maintained by the Sup developers.</p>
