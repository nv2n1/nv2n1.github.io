---
title: "nntidy(1)"
name: "nntidy"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nntidy/"
description: "nntidy – tidy your personal .newsrc file"
---

<p>nntidy – tidy your personal .newsrc file</p> <h2>SYNOPSIS</h2>
<pre><code>nntidy [ -aciNQrsuv ] [ group ]...</code></pre><h2>DESCRIPTION</h2>
<p><b>nntidy</b> will clean out non-existing groups, adjust obviously wrong article numbers, and remove badly formed lines from your .newsrc file.</p>
<p>It may optionally remove ignored groups, unsubscribed groups, and groups which are not part of your presentation sequence or the groups specified on the command line.</p>
<p>You should run <b>nntidy</b> if your rc file has been corrupted for some reason.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-a</b></dt> 
<dd>Equivalent to <b>-cisu.</b></dd> 
<dt><b>-c</b></dt> 
<dd>Remove unrecognized lines. This will also remove the `options' line used by some older news readers, such as <b>readnews</b>(1)</dd> 
<dt><b>-i</b></dt> 
<dd>Remove entries for groups which are ignored in the database, e.g. entries marked with `X' in the GROUPS file.</dd> 
<dt><b>-r</b></dt> 
<dd>Remove entries for unsubscribed groups.</dd> 
<dt><b>-s</b></dt> 
<dd>Remove entries which are not included in the group presentation sequence defined in the init file. If one or more groups are specified on the command line, entries not matched by these groups (and their subgroups etc) will be removed. <p>Notice that depending on how you construct the presentation sequence, this may cause unsubscribed groups to be removed from .newsrc, but this will not normally happen.</p> </dd> 
<dt><b>-u</b></dt> 
<dd>Truncate entries for unsubscribed groups, by removing the article numbers and leaving only the news group name and the `!' mark.</dd> 
<dt><b>-v</b></dt> 
<dd>Verbose operation. Reports each change made to the .newsrc file.</dd> 
<dt><b>-N</b></dt> 
<dd>No update mode. The requested operations are performed, but the result is not written back to disk. This can be used with the <b>-v</b> option to see whether tidying is required.</dd> 
<dt><b>-Q</b></dt> 
<dd>Quiet operation. The version information is not printed.</dd>
</dl> <h2>FILES</h2>
<p>~/.newsrc	The record of read articles <br/> ~/.newsrc.tidy	The original rc file before tidy</p> <h2>SEE ALSO</h2>
<p>nn(1), nncheck(1), nngoback(1), nngrab(1), nngrep(1), nnpost(1) <br/> nnadmin(1M), nnusage(1M), nnmaster(8)</p> <h2>AUTHOR</h2>
<p>Kim F. Storm, Texas Instruments A/S, Denmark <br/> E-mail: storm@texas.dk</p>
