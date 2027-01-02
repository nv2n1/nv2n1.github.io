---
title: "forktracer.conf(5)"
name: "forktracer-conf"
section: "5"
letter: "f"
url: "/docs/linux/man/5-forktracer-conf/"
description: "forktracer.conf – apt-forktracer configuration file"
---

<p>forktracer.conf – apt-forktracer configuration file</p>
 <h2>DESCRIPTION</h2>
<p><b>apt-forktracer</b> reports &quot;non-standard&quot; packages which are installed in the system. The configuration files let you ignore (skip reporting) some of them, provided they meet certain criteria. The program reads the <i>/etc/apt/forktracer.conf</i> file, as well as <i>/etc/apt/forktracer.d/*.conf</i> (skipping hidden files).</p>

<p>A config file consists of any number of stanzas, separated with at least one empty lines. A stanza has the following format:</p>

<pre>    Package: package
    Accept-Origin: origin1
    Track-Origin: origin2
    Track-Version: version</pre>
<p>All these lines in a stanza are required, and they have the following meaning:</p>
<dl> 
<dt><b>package</b></dt> 
<dd>the name of the package to which this stanza applies</dd> 
<dt><b>origin1</b></dt> 
<dd>the value of the Origin field of the source, from which a package should be ignored. A package will be ignored, if its candidate version comes from <b>source1</b>, and at the same time meets the condition given by the <b>Track-*</b> fields. A special value <b>*</b> means, that a package should be ignored regardless of the source of the candidate version.</dd> 
<dt><b>origin2</b></dt> 
<dd>the value of the Origin field of the source, from which the newest available version should be tracked. A special value <b>*</b> means, that a generally newest available version should be tracked, regardless of source.</dd> 
<dt><b>version</b></dt> 
<dd>is the required version string available from the <b>origin2</b> source. Apart from a literal version string, the following special values may be used: <b>=candidate</b>, which means the current candidate version, and <b>=candidate-base</b>, which means the base version (see below) of the current candidate version.</dd>
</dl>
<p>The above stanza would cause <b>package</b> to be skipped from program output, as long as its candidate version comes from <b>origin1</b>, and at the same time its newest version available from <b>origin2</b> equals <b>version</b>.</p>
<p>If there is more than one stanza for a given package, then it is omitted from the program output if at least one of them matches the current situation.</p>
 <h3>Base version definition</h3>
<p>A base version is extracted from a given version by stripping from its end the shortest string starting with a tilde character. For example for version <b>1:1.2-3~4~5</b> the base version is <b>1:1.2-3~4</b>.</p>
 <h3>Default configuration</h3>
<p>If for a given package <b>package</b> there is no stanza in the configuration, then the program acts as if the following two stanzas existed:</p>

<pre>    Package: package 
    Accept-Origin: *
    Track-Origin: distributor
    Track-Version: =candidate
    Package: package
    Accept-Origin: *
    Track-Origin: distributor
    Track-Version: =candidate-base</pre>
<p>where <b>distributor</b> is the system distributor's identifier, as returned by <b>lsb_release --id</b> or by the <b>DISTRIB_ID</b> field in the <i>/etc/lsb-release</i> file.</p>

 <h2>EXAMPLES</h2> <h3>Unofficial package</h3>
<p><b>apt-forktracer</b> reports packages which are not available from any official source, for example:</p>

<pre>    puppet-softwarelab (0.2) [SoftwareLab: 0.2 0.1]</pre>
<p>The following stanza makes it skip such packages:</p>

<pre>    Package: puppet-softwarelab
    Accept-Origin: SoftwareLab
    Track-Origin: *
    Track-Version: =candidate</pre>
<p>If the <b>puppet-softwarelab</b> package will be &quot;pinned&quot; to &quot;release o=Softwarelab&quot;, then such configuration will make <b>apt-forktracer</b> report if <b>puppet-softwarelab</b> appears in any source other than <b>SoftwareLab</b> in a version newer than the one available from it.</p>
 <h3>Backport</h3>
<p>Installing a backport has a similar effect to installing an unofficial package:</p>

<pre>    spamc (3.2.3-0.volatile1) [Debian: 3.1.7-2] [volatile.debian.org: 3.2.3-0.volatile1]</pre>
<p>The following stanza will cause such package to be skipped:</p>

<pre>    Package: spamc
    Accept-Origin: volatile.debian.org
    Track-Origin: *
    Track-Version: =candidate</pre>
<p>In this situation a small official version string change (for example to 3.1.7-2etch1) will be silently ignored. Such configuration is therefore only suitable for cases where you trust the person providing the backport to carefully track changes in the stable edition and make sure they are incorporated in the backport they are distributing. In other cases, you should probably use the following configuration.</p>
 <h3>Own modifications</h3>
<p>Sometimes there is a situation where you make minor changes to a package, and you would like to know when a new official stable version is released, so that you can update your modified version.</p>

<pre>    policyd-weight (0.1.14-beta-6etch2.0.sl.1) [Debian: 0.1.14-beta-6etch2] [SoftwareLab: 0.1.14-beta-6etch2.0.sl.1]</pre>
<p>The following configuration is useful in such cases:</p>

<pre>    Package: policyd-weight
    Accept-Origin: SoftwareLab
    Track-Origin: Debian
    Track-Version: 0.1.14-beta-6etch2</pre>
<p>It is worth mentioning, that if you apply a certain convention when numbering the modified version, then the <b>Default configuration</b> described before is sufficient. In this case, if the modified version would have a version number such as <b>0.1.14-beta-6etch2~sl.1</b> then the above-mentioned stanza would be unnecessary. What is more, there would be no need to keep any configuration up-to-date in case of new stable version releases, because the default configuration is created dynamically based on the current situation.</p>
 <h2>FILES</h2>
<p><i>/etc/apt/forktracer.conf</i> <br/> <i>/etc/apt/forktracer.d/*.conf</i></p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-apt-cache/">apt-cache</a></b>(8), <b>apt-forktracer</b>(8), <b><a href="/docs/linux/man/5-apt_preferences/">apt_preferences</a></b>(5).</p>
