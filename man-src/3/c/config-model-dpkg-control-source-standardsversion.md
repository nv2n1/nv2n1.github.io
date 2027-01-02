---
title: "Config::Model::Dpkg::Control::Source::StandardsVersion(3)"
name: "config-model-dpkg-control-source-standardsversion"
section: "3"
letter: "c"
url: "/docs/linux/man/3-config-model-dpkg-control-source-standardsversion/"
description: "Config::Model::Dpkg::Control::Source::StandardsVersion – Standards-Version model"
---

<p>Config::Model::Dpkg::Control::Source::StandardsVersion – Standards-Version model</p> <h2>SYNOPSIS</h2>
<pre><code> Internal use for DPkg model</code></pre><h2>DESCRIPTION</h2>
<p>This class is derived from Config::Model::Value. Its purpose is to provide a default value for &quot;Standard-Version&quot; parameter using Lintian library.</p> <h2>METHODS</h2> <h3>compare_with_last_version</h3>
<p>Compare passed version with the latest version of &quot;Standards-Version&quot;. This last version is retrieved from &quot;lintian&quot; package. The comparison is done with Sort::Versions.</p>
<p>This methods return -1, 0 or 1 depending if the passed version is older, equal or newer than latest version of &quot;Standards-Version&quot;</p>
<p>Example:</p>

<pre> $self-&gt;compare_with_last_version('3.9.1'); # returns -1
</pre> <h2>AUTHOR</h2>
<p>Dominique Dumont, ddumont [AT] cpan [DOT] org</p> <h2>SEE ALSO</h2>
<p>Config::Model, Config::Model::Value,</p>
