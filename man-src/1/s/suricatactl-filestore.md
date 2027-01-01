---
title: "suricatactl-filestore(1)"
name: "suricatactl-filestore"
section: "1"
letter: "s"
url: "/docs/linux/man/1-suricatactl-filestore/"
description: "suricatactl-filestore – Perform actions on filestore"
---

<p>suricatactl-filestore – Perform actions on filestore</p> <h2>SYNOPSIS</h2>
<pre><code>suricatactl filestore [-h] &lt;command&gt; [&lt;args&gt;]</code></pre><h2>DESCRIPTION</h2>
<p>This command lets you perform certain operations on Suricata filestore.</p> <h2>OPTIONS</h2> <dl> 
<dt><b>-h</b></dt> 

</dl><p>Get help about the available commands.</p> <h2>COMMANDS</h2>
<p><b>prune [-h|--help] [-n|--dry-run] [-v|verbose] [-q|--quiet] -d &lt;DIRECTORY&gt;</b> <b>--age &lt;AGE&gt;</b></p>
<p>Prune files older than a given age.</p>
<p>-d &lt;DIRECTORY&gt; | --directory &lt;DIRECTORY&gt; is a required argument which tells that user must provide the suricata filestore directory on which all the specified operations are to be performed.</p>
<p>--age &lt;AGE&gt; is a required argument asking the age of the files. Files older than the age mentioned with this option shall be pruned.</p>
<p>-h | --help is an optional argument with which you can ask for help about the command usage.</p>
<p>-n | --dry-run is an optional argument which makes the utility print only what would happen</p>
<p>-v | --verbose is an optional argument to increase the verbosity of command.</p>
<p>-q | --quiet is an optional argument that helps log errors and warnings only and keep silent about everything else.</p> <h2>BUGS</h2>
<p>Please visit Suricata's support page for information about submitting bugs or feature requests.</p> <h2>NOTES</h2> <dl> 
<dt>•</dt> 
<dd>Suricata Home Page</dd>
</dl> <p><i>https://suricata.io/</i></p><dl> 
<dt>•</dt> 
<dd>Suricata Support Page</dd>
</dl> <p><i>https://suricata.io/support/</i></p><h2>COPYRIGHT</h2>
<p>2016-2026, OISF</p>
