---
title: "dnf5-comps(7)"
name: "dnf5-comps"
section: "7"
letter: "d"
url: "/docs/linux/man/7-dnf5-comps/"
description: "dnf5-comps – Comps Groups And Environments"
---

<p>dnf5-comps – Comps Groups And Environments</p> <h2>DESCRIPTION</h2>
<p>Comps files are used for grouping of packages into functional groups. They are stored in repository metadata files under the <b>comps.xml</b> filename.</p>
<p>There are two types of structures that can be used for grouping. The first is a <i>group</i> which is composed of lists of packages. The second one is an <i>environment</i> that is composed from the groups.</p>
<p>Each <i>environment</i> is made of mandatory and optional groups. All mandatory groups have to be installed, so the <i>environment</i> is marked as <i>installed</i>. Optional groups are not installed by default, they have to be added using the <b>--with-optional</b> argument.</p>
<p>In the <i>group</i>, there are four levels of packages:</p> <dl> 
<dt><b><i>mandatory</i></b></dt> 
<dd> <pre>These are the essential packages for the functionality of the group.
These have to be installed for the group to be considered <b>installed</b>.</pre>  </dd> 
<dt><b><i>default</i></b></dt> 
<dd> <pre>These are packages installed together with mandatory packages.
They can be excluded, f.e. using the <b>--exclude=PACKAGE-SPEC-N,...</b> argument.</pre>  </dd> 
<dt><b><i>optional</i></b></dt> 
<dd> <pre>These packages are not installed by default.
They can be included using the <b>--with-optional</b> argument.</pre>  </dd> 
<dt><b><i>conditional</i></b></dt> 
<dd> <pre>These packages are brought in the transaction if their required package is to be installed.</pre>  </dd>
</dl><p>For commands operating with groups and environments, see references below.</p> <h2>SEE ALSO</h2> <pre><b>dnf5-group(8)</b>, Group command
<b>dnf5-environment(8)</b>, Environment command
<b>dnf5-specs(7)</b>, Patterns specification</pre>

<h2>Author</h2>
<p>See AUTHORS.md in dnf5 source distribution.</p> <h2>Copyright</h2>
<p>Contributors to the dnf5 project.</p>
