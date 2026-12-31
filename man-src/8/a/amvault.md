---
title: "amvault(8)"
name: "amvault"
section: "8"
letter: "a"
url: "/docs/linux/man/8-amvault/"
description: "amvault – Copy Amanda dumps from one volume to another"
---

<p>amvault – Copy Amanda dumps from one volume to another</p> <h2>SYNOPSIS</h2>
<pre><code>amvault [-o configoption...] [--dry-run | -n] [--quiet | -q] [--fulls-only] [--latest-fulls] [--incrs-only] [--exact-match] [--export] [--no-interactivity] [--src-timestamp src-timestamp]
[--src-storage src-storage] [--dest-storage dest-storage] [--no-uniq] [--delayed] [--run-delayed] config [hostname [ disk [ date [ level [ hostname [dumpspec...] ] ] ] ]]</code></pre><h2>WARNING</h2>
<p>This application is not yet in its final form, and is subject to major revision in subsequent versions of Amanda. Backward compatibility is not guaranteed.</p>
<p>Behavior change in 3.5.2: Amvault will not vault a dump if there is already a copy of it on the destination storage.</p>
<p>Note that Amanda restore/recover operations will request tertiary media by label when dumpfiles are not found on secondary media, but there is no provision to automatically fetch such media from a different changer</p>
<p>Feedback on and patches to this application are invited and encouraged!</p> <h2>DESCRIPTION</h2>
<p>Amvault is conceptually equivalent to &quot;amfetchdump | taper&quot;. That is, it reads specified dumps from secondary media and re-writes them on tertiary media.</p>
<p><b>Amvault</b> Copies dumps selected by the specified filters onto volumes on the storage <b>dest-storage</b>.</p> <h3>Secondary Media</h3>
<p>The dumps to be read from secondary media can be specified by any combination of dump specifications, <b>--fulls-only</b>, <b>--latest-fulls</b>, <b>--incrs-only</b>, and <b>--src-timestamp</b>. At least one must be specified, lest amvault attempt to vault all dumps in the catalog. See <b><a href="/docs/linux/man/7-amanda-match/">amanda-match</a></b>(7) for more information on dump specifications.</p>
<p>Note that the datestamp given in the dumpspec is the <i>dump</i> datestamp - the run in which the backup was taken on the Amanda client. The <b>--src-timestamp</b>, on the other hand, is the <i>write</i> timestamp - the run in which the dump was written to secondary media. The latter option facilitates duplicating the results of an entire backup run, including any dumps that might have been flushed from holding disk.</p> <h3>Tertiary Media</h3>
<p>The amvault-storage is the default destination storage.</p>
<p>If <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5) contains the new <b>part-size</b> splitting parameters, then amvault will use them without any additional configuration. However, if the configuration still uses the old splitting parameters (<b>tape_splitsize</b>, <b>split_diskbuffer</b>, and <b>fallback_splitsize</b>), then amvault will need some additional configuration in order to properly split dumps to tertiary media. To do so, specify a new tapetype in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), say &quot;TERTIARY&quot;, and set the <b>part-size</b> and other appropriate parameters there. Then reference that tapetype in the amvault invocation:</p>

<pre>    amvault -otapetype=TERTIARY ...</pre> <h2>OPTIONS</h2>
<p><b>--dest-storage</b> <i>dest-storage</i></p>
<p>The vaulted dumps are written to the specified storage.</p><p>If the <i>vault-storage</i> option is specified in <b><a href="/docs/linux/man/5-amanda-conf/">amanda.conf</a></b>(5), amvault will use that storage as the default destination. If not, a destination storage must be specified on the amvault command line.</p> <p><b>--dry-run</b>, <b>-n</b></p>
<p>Cause amvault to print the dumps it would vault, but not actually perform any vaulting operations.</p>
<p><b>--exact-match</b></p>
<p>The host and disk names in the dumpspecs are parsed as exact values.</p>
<p><b>--export</b></p>
<p>Cause amvault to attempt to move completed tertiary volumes to import/export slots, where they can be more easily removed by an operator.</p>
<p><b>--fulls-only</b></p>
<p>Only full (level-0) dumps are copied.</p>
<p><b>--incrs-only</b></p>
<p>Only incremental (level &gt; 0) dumps are copied.</p>
<p><b>--latest-fulls</b></p>
<p>The latest full of every DLE in the disklist that do not have the <b>skip</b> <b>strategy</b>.</p>
<p><b>--no-interactivity</b></p>
<p>Disable interactivity if a source or destination volume is not found.</p>
<p><b>--no-uniq</b></p>
<p>Allow to vault a dump even if the storage already have a copy.</p>
<p><b>--delayed</b></p>
<p>Schedule the vault to be run later.</p>
<p><b>--run-delayed</b></p>
<p>Run the delayed vault, it is the same as running:</p>
<pre>amdump CONF --no-flush --no-dump --vault -ostorage= -ovault-storage=$dest-storage</pre> <p><b>--quiet</b>, <b>-q</b></p>
<p>Suppress the progress messages normally printed to the terminal as dumps are being copied.</p>
<p><b>--src-labelstr</b> <i>labelstr</i></p>
<p>Only dumps from volumes matching labelstr are copied.</p><p>labelstr is a Perl regular expression, and will be matched as a substring of the volume labels -- it may be necessary to anchor the labelstr with &quot;^&quot; and/or &quot;$&quot; in order to prevent undesired partial matches.</p>
<p>Also note that if a dump is split across multiple volumes and labelstr matches only one of those volumes, amvault will not select that dump for copying. For this reason, it is generally safer to to select dumps directly using other filters, in which case amvault will be able to retrieve parts of split dumps from whatever volume they were originally written to.</p> <p><b>--src-storage</b> <i>src-storage</i></p>
<p>Only dumps found on the specified storage are copied. (If this option is not given, all available source storages will be searched.)</p>
<p><b>--src-timestamps</b> <i>src-timestamps</i></p>
<p>Specifies the timestamps in the format 'YYYYMMDDHHMMSS' of the run to vault, can be &quot;latest&quot;, then the most recent amdump or amflush run will be used.</p>
<p><b>-o</b> <i>configoption</i></p>
<p>See the &quot;<b>CONFIGURATION OVERRIDE</b>&quot; section in <b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8).</p> <h2>EXAMPLES</h2>
<p>Vault all dump written to tape in the latest amdump or amflush run:</p>
<pre>$ amvault --src-timestamps latest CONF</pre>
<p>Vault all dump written on the run of December 7 2011 12:13:14 :</p>
<pre>$ amvault --src-timestamps 20111207121314 CONF</pre>
<p>Vault all dump dumped on any run of December 7 2011:</p>
<pre>$ amvault CONF \* \* 20111207</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-amanda/">amanda</a></b>(8), <b><a href="/docs/linux/man/7-amanda-changers/">amanda-changers</a></b>(7), <b><a href="/docs/linux/man/8-amfetchdump/">amfetchdump</a></b>(8)</p>
<p>The Amanda Wiki: : http://wiki.zmanda.com/</p> <h2>AUTHOR</h2>
<p><b>Dustin J. Mitchell</b> &lt;dustin@zmanda.com&gt;</p>
<p>Zmanda, Inc. (http://www.zmanda.com)</p>
