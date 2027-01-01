---
title: "gfncopy(1)"
name: "gfncopy"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfncopy/"
description: "gfncopy – Manipulate number of file replicas automatically created"
---

<p>gfncopy – Manipulate number of file replicas automatically created</p> <h2>SYNOPSIS</h2>
<p>gfncopy [-vh] path</p><p>gfncopy [-vh] [-C | -M] -s NCOPY path</p><p>gfncopy [-vh] [-C | -M] -S REPATTR path</p><p>gfncopy [-vh] -r path [path...]</p><p>gfncopy [-vh] -c path</p><p>gfncopy [-v] -w [-t TIMEOUT] path [path...]</p><h2>DESCRIPTION</h2>
<p>gfncopy manipulates the number of file replicas automatically created. When no option is specified, it displays the specified number of file replicas. When replication attributes of both NCOPY and REPATTR are set to a file, these attributes are displayed in two lines. With the <b>-v</b> option, it also displays path names up to the ancient directory that specifies the number of file repilcas.</p> <h2>OPTIONS</h2>
<p><b>-s</b> <i>NCOPY</i></p>
<p>specifies the attribute for automatic replication represented by the number of file replicas to a file or directory. <i>NCOPY</i> is stored in the extended attribute of gfarm.ncopy.</p>
<p><b>-S</b> <i>REPATTR</i></p>
<p>specifies the attribute for automatic replication represented by host groups to a file or directory.</p><p>When both <i>NCOPY</i> and <i>REPATTR</i> are set to a same file, the following number of replicas will be created. If N is the total number of replicas specified by REPATTR, and N is greater than NCOPY, at least N replicas will be created. Otherwise, replicas will be created according to REPATTR, and more replicas will be added until total number of replicas reaches NCOPY. <i>REPATTR</i> is stored in the extended attribute of gfarm.replicainfo.</p>
<p>a <i>REPATTR</i> is represented by the following BNF:</p>
 <pre>    &lt;repattr&gt; ::= &lt;an_attr&gt; | &lt;an_attr&gt; ',' &lt;repattr&gt;
    &lt;an_attr&gt; ::= &lt;host_group&gt; ':' &lt;num_rep&gt;
    &lt;host_group&gt; ::= &lt;string&gt;
    &lt;num_rep&gt; ::= &lt;integer&gt;
  e.g.)
    group0:2
    group0:1,group1:2,group2:3</pre> <p><b>-C</b></p>
<p>If the replication attribute exists already on the file, <b>gfncopy</b> with the <b>-s</b> or <b>-S</b> options fails.</p>
<p><b>-M</b></p>
<p>If the replication attribute does not exist on the file, <b>gfncopy</b> with the <b>-s</b> or <b>-S</b> options fails.</p>
<p><b>-r</b></p>
<p>removes the specified replication attributes.</p><p>The <i>path</i> can be specified multiple times.</p> <p><b>-c</b></p>
<p>displays the number of file repicas the file really has.</p>
<p><b>-w</b></p>
<p>checks whether or not the file replicas have been created according to the replication attributes (NCOPY or REPATTR), otherwise waits for the completion of the replication.</p><p>The <i>path</i> can be specified multiple times.</p>
<p>If the <i>path</i> is a directory, files in subdirectories are checked.</p> <p><b>-t</b> <i>TIMEOUT</i></p>
<p>specifies the time in seconds for the <b>-w</b> option to wait until automatic replication starts. Timeout does not occur while the replication is running. Default is 30 seconds.</p>
<p><b>-h</b></p>
<p>processes symbolic link instead of any referenced files.</p>
<p><b>-v</b></p>
<p>displays verbose messages.</p>
<p><b>-?</b></p>
<p>displays a list of command options.</p> <h2>SEE ALSO</h2>
<p><b>gfhostgroup</b>(1), <b>gfarm_attr</b>(5)</p>
