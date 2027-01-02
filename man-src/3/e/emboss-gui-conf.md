---
title: "EMBOSS::GUI::Conf(3)"
name: "emboss-gui-conf"
section: "3"
letter: "e"
url: "/docs/linux/man/3-emboss-gui-conf/"
description: "EMBOSS::GUI::Conf – repository for EMBOSS::GUI site-specific configuration"
---

<p>EMBOSS::GUI::Conf – repository for EMBOSS::GUI site-specific configuration</p> <h2>AUTHOR</h2>
<p>Luke McCarthy &lt;lukem@gene.pbi.nrc.ca&gt;</p> <h2>SYNOPSIS</h2>
<pre><code>  use EMBOSS::GUI::Conf;
  
  $conf = EMBOSS::GUI::Conf-&gt;new();
  foreach $app ($conf-&gt;apps) {
        ($name, $doc) = @$app;
        if (!$conf-&gt;is_excluded($name)) {
                ...
        }
  }
  foreach $group ($conf-&gt;groups) {
        $group_name = shift @$group;
        if (!conf-&gt;is_excluded($group_name) {
                foreach $app (@$group) {
                        ($name, $doc) = @$app;
                        ...
                }
        }
  }</code></pre><h2>DESCRIPTION</h2>
<p>EMBOSS::GUI::Conf contains site-specific configuration information for EMBOSS::GUI. Consult the source for a description of the variables that can be set.</p>
<p>Public methods are described below:</p>
<dl> 
<dt><b>new()</b></dt> 
<dd>Returns a new EMBOSS::GUI::Conf object. This method stores the EMBOSS::GUI::Conf package variables in the object hash, ensures that the specified output path is writeable and adds the EMBOSS binaries to the path.</dd> 
<dt><b>apps()</b></dt> 
<dd>Returns a list of available EMBOSS applications. Each element of the list is a reference to an array containing the name and description of an application.</dd> 
<dt><b>groups()</b></dt> 
<dd>Returns a list of application groups. Each element of the list is a reference to an array containing the name of the group and a list of applications belonging to that group (each application is in turn a reference to an array as described in <b>apps()</b> above.) Note that an individual application can appear in multiple groups.</dd> 
<dt>is_excluded($subject)</dt> 
<dd>Returns true if the subject is being excluded from public display, false otherwise. <p>$subject is the name of an application or application group as it appears in the output from wossname.</p> </dd> 
<dt><b>databases()</b></dt> 
<dd>Returns a list of available databases. Each element of the list is the name of a database, suitable for use in a USA.</dd> 
<dt><b>matrices()</b></dt> 
<dd>Returns a list of available alignment scoring matrices. Each element of the list is a reference to an array containing the filename of the scoring matrix, suitable for use as the value of a matrix or matrixf argument, and a description of the matrix.</dd> 
<dt><b>codon_usage_tables()</b></dt> 
<dd>Returns a list of available codon usage tables. Each element of the list is a reference to an array containing the filename of the codon usage table, suitable for use as the value of a codon argument, and the name of the species from which it is derived.</dd>
</dl> <h2>BUGS</h2>
<p>None that I know of.</p> <h2>COPYRIGHT</h2>
<p>Copyright (c) 2004 Luke McCarthy. All rights reserved. This program is free software. You may copy or redistribute it under the same terms as Perl itself.</p>
