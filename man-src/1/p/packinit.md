---
title: "packinit(1)"
name: "packinit"
section: "1"
letter: "p"
url: "/docs/linux/man/1-packinit/"
description: "packinit – initialize or update your .package file"
---

<p>packinit – initialize or update your .package file</p> <h2>SYNOPSIS</h2>
<pre><code>packinit</code></pre><h2>DESCRIPTION</h2>
<p><b>Packinit</b> will create (or update) a <i>.package</i> file, so that all the <b>dist</b> tools can be smart and know some basic things about your package, such as its revision number, or the e-mail address of its maintainer.</p>
<p><i>Packinit</i> should be run from the top level directory of your package, before using any other <i>dist</i> tool. Later on, you may rerun it to update some of its values. <i>Packinit</i> will create a single file and leave the remaining of your directory undisturbed.</p> <h2>VARIABLES</h2>
<p><i>Packinit</i> defines the following variables in your <i>.package</i> file:</p>
<dl> 
<dt>baserev</dt> 
<dd>The baseline revision number.</dd> 
<dt>cext</dt> 
<dd>The list (space separated) of file extensions identifying potential holders of C symbols. This is added to the default .[chyl] extension lookup. Shell-style patterns may be used.</dd> 
<dt>changelog</dt> 
<dd>The name of the <i>ChangeLog</i> file managed by <i>patlog</i>.</dd> 
<dt>changercs</dt> 
<dd>Boolean stating whether RCS logs are to be made part of <i>ChangeLog</i>.</dd> 
<dt>copyright</dt> 
<dd>Name of the file used for Copyright expansion.</dd> 
<dt>ftpdir</dt> 
<dd>Directory where patches are located on the FTP site.</dd> 
<dt>ftpsite</dt> 
<dd>Name of the FTP site where patches may be retrieved from.</dd> 
<dt>list_addr</dt> 
<dd>Address of the package mailing list where users may post messages to.</dd> 
<dt>list_manager</dt> 
<dd>Type of list manager attached to the list administrative request address.</dd> 
<dt>list_name</dt> 
<dd>Name of the package users mailing list.</dd> 
<dt>list_request</dt> 
<dd>Address where subscribe and unsubscribe requests for the package mailing list should be sent to.</dd> 
<dt>list_sub</dt> 
<dd>Format of the subscribe requests.</dd> 
<dt>list_unsub</dt> 
<dd>Format of the unsubscribe requests.</dd> 
<dt>list_users</dt> 
<dd>A boolean string set to 'true' when there is a mailing list set up for discussion about the package.</dd> 
<dt>mailagent</dt> 
<dd>A boolean string set to 'true' when people are allowed to retrieve patches via mailagent <i>@SH mailpatch</i> commands.</dd> 
<dt>maintloc</dt> 
<dd>E-mail address of the package maintainer, preferably in Internet format.</dd> 
<dt>maintname</dt> 
<dd>Full name of the package maintainer.</dd> 
<dt>mydiff</dt> 
<dd>Name of the <i>diff</i> program to be used when computing a patch.</dd> 
<dt>newsgroups</dt> 
<dd>Newsgroup list where new patches should be posted to, empty for no postings.</dd> 
<dt>orgname</dt> 
<dd>Full name of the organization where the package maitainer resides, or path to a file containing that name.</dd> 
<dt>package</dt> 
<dd>Name of the package.</dd> 
<dt>packver</dt> 
<dd>Version of the <i>packinit</i> program that built the <i>.package</i> file.</dd> 
<dt>patchbranch</dt> 
<dd>Name of the RCS branch used to store subsequent updates of a file after a baseline has been released.</dd> 
<dt>recipients</dt> 
<dd>People who should be sent newly issued patches.</dd> 
<dt>shext</dt> 
<dd>The list (space separated) of file extensions identifying potential holders of shell symbols. This is added to the default .SH extension lookup. Shell-style patterns may be used. Note that only .SH extensions are looked up by Configure for automatic shell extraction with variable substitutions, no matter what this variable is set to.</dd>
</dl> <h2>FILE</h2>
<dl> 
<dt>.package</dt> 
<dd>File holding all the package-related values</dd>
</dl> <h2>AUTHORS</h2>
<p>Larry Wall &lt;lwall@netlabs.com&gt; (version 2.0) <br/> Raphael Manfredi &lt;Raphael.Manfredi@pobox.com&gt;</p> <h2>SEE ALSO</h2>
<p>dist(7).</p>
