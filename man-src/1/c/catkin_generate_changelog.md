---
title: "catkin_generate_changelog(1)"
name: "catkin_generate_changelog"
section: "1"
letter: "c"
url: "/docs/linux/man/1-catkin_generate_changelog/"
description: "catkin_generate_changelog – generate a REP-0132 CHANGELOG.rst"
---

<p>catkin_generate_changelog – generate a REP-0132 CHANGELOG.rst</p>
 <h2>SYNOPSIS</h2>
<pre><code>catkin_generate_changelog [-h] [-a] [--print-root] [-y]</code></pre><h2>DESCRIPTION</h2>
<p>Generate a REP-0132 CHANGELOG.rst</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-h, --help</dt> 
<dd>show this help message and exit  </dd> 
<dt>-a, --all</dt> 
<dd>Generate changelog for all versions instead of only the forthcoming one (only supported when no changelog file exists yet)  </dd> 
<dt>--print-root</dt> 
<dd>Output changelog content to the console as if there would be only one package in the root of the repository <p>-y, --non-interactive Run without user interaction, confirming all questions with 'yes'</p>  </dd>
</dl> <h2>AUTHOR</h2>
<p>Willow Garage and the Open Source Robotics Foundation.</p>
