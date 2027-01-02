---
title: "dnf5.conf-deprecated(5)"
name: "dnf5-conf-deprecated"
section: "5"
letter: "d"
url: "/docs/linux/man/5-dnf5-conf-deprecated/"
description: "dnf5.conf-deprecated – Config Options that are deprecated in DNF5"
---

<p>dnf5.conf-deprecated – Config Options that are deprecated in DNF5</p>
<p><i>DNF5</i> has some options that are deprecated. This section documents the options that are deprecated and will be removed in the future.</p>
<p>If you find any issue, please, open a ticket at &lt;https://github.com/rpm-software-management/dnf5/issues&gt;.</p> <p><b>Warning:</b></p> <p>All config options documented here are deprecated.</p><dl> 
<dt><b><b>strict</b></b></dt> 
<dd>boolean <p>If disabled, all unavailable packages or packages with broken dependencies given to DNF5 command will be skipped without raising the error causing the whole operation to fail. Currently works for install command only.</p> <p>Default: <b>True</b>.</p> </dd>
</dl><dl> 
<dt><b><b>deltarpm</b></b></dt> 
<dd>boolean <p>If enabled, DNF5 will save bandwidth by downloading much smaller delta RPM files, rebuilding them to RPM locally. However, this is quite CPU and I/O intensive.</p> <p>Default: <b>False</b>.</p> </dd>
</dl><dl> 
<dt><b><b>deltarpm_percentage</b></b></dt> 
<dd>integer <p>When the relative size of delta vs pkg is larger than this, delta is not used. (Deltas must be at least 25% smaller than the pkg). Use <b>0</b> to turn off delta rpm processing. Local repositories (with &lt;file://&gt; baseurl) have delta rpms turned off by default.</p> <p>Default: <b>75</b></p> </dd>
</dl><dl> 
<dt><b><b>retries</b></b></dt> 
<dd>integer <p>Set the number of total retries for downloading packages. The number is cumulative, so e.g. for <b>retries=10</b>, DNF5 will fail after any package download fails for eleventh time.</p> <p>Setting this to <b>0</b> makes DNF5 try forever.</p> <p>Default: <b>10</b>.</p> </dd>
</dl><h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
