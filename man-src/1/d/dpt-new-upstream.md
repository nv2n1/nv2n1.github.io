---
title: "dpt-new-upstream(1)"
name: "dpt-new-upstream"
section: "1"
letter: "d"
url: "/docs/linux/man/1-dpt-new-upstream/"
description: "dpt-new-upstream – list packages with newer upstream versions"
---

<p>dpt-new-upstream – list packages with newer upstream versions</p> <h2>SYNOPSIS</h2>
<pre><code>dpt new-upstream [--help|-h] [--man|-m] [--limit|-l PACKAGES_LIST_FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>dpt new-upstream</b> queries UDD's DMD for newer upstream versions, compares the results to the local git clones, categorizes the found packages, and outputs tables by category. If this reminds you of PET -- you're not wrong to assume that there was some inspiration taken from there.</p>
<p>/*</p>
<dl> 
<dt>UDD: Ultimate Debian Database</dt> 
 
<dt>DMD: Debian Maintainer Dashboard</dt> 
 
<dt>PET: Package Entropy Tracker</dt> 

</dl>
<p>*/</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>--help|-h</b></dt> 
<dd>Show this help.</dd> 
<dt><b>--man|-m</b></dt> 
<dd>Show full manpage.</dd> 
<dt><b>--limit|-l PACKAGES_LIST_FILE</b></dt> 
<dd>Output the intersection of the full result set and of the set of packages found in &quot;PACKAGES_LIST_FILE&quot;. <p>&quot;PACKAGES_LIST_FILE&quot; must be in YAML format used by Tails build manifests, for example:</p> <p>&lt;https://nightly.tails.boum.org/build_Tails_ISO_stable/lastSuccessful/archive/latest.build-manifest&gt;</p> <p>Known issue: the current implementation assumes that every binary package on this list is built from an identically named source package.</p> </dd>
</dl> <h2>CONFIGURATION</h2>
<p><b>dpt new-upstream</b> uses the &quot;DPT_PACKAGES&quot; environment variable.</p>
<p>See <b>dpt-config</b>(5) for details.</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright 2018-2025, gregor herrmann &lt;gregoa@debian.org&gt;</p>
<p>Copyright 2019, intrigeri &lt;intrigeri@boum.org&gt;</p>
<p>Released under the same terms as Perl itself, i.e. Artistic or GPL-1+.</p>
