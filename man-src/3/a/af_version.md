---
title: "af_version(3)"
name: "af_version"
section: "3"
letter: "a"
url: "/docs/linux/man/3-af_version/"
description: "af_saverev, af_newgen, af_setbusy, af_sstate, af_svnum – version control in AtFS"
---

<p>af_saverev, af_newgen, af_setbusy, af_sstate, af_svnum – version control in AtFS</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;atfs.h&gt;
int af_saverev (Af_key *busyAso, Af_key *saveAso, int generation, int storeType)
int af_newgen (Af_key *aso, Af_key *newAso)
int af_setbusy (Af_key *busyAso, Af_key *aso, Af_key *prevAso)
int af_sstate (Af_key *aso, int state)
int af_svnum (Af_key *aso, int gen, int rev)
int af_predsucc (Af_key *inAso, int mode, Af_key *outAso)</code></pre><h2>DESCRIPTION</h2>
<p><i>af_saverev</i> makes a copy of the ASO identified by <i>busyAso</i>. This new ASO gets the status <i>saved</i> and a version number according to the following scheme:</p>

<p>The initial revision is numbered by generation number 1 and revision number 0. All other saved versions get version numbers built from these of their predecessors by preserving the generation number and increasing the revision number by 1.</p>
<p>Usually, versions are added to the most recent generation. This is indicated by giving the <i>generation</i> parameter <i>AF_LASTVERS</i>. It is also possible to add the new version to an older generation, indicated by an explicit <i>generation</i> number. In this case, the predecessor of the new version is the most recent version of the named generation and the version number is built accordingly.</p>
<p>The <i>storeType</i> argument says, whether the new version shall be stored as delta (difference) to its predecessor version or completely. Valid values are AF_STORE_DELTA (default) and AF_STORE_COMPLETE.</p>
<p>All attributes except version status and version number (including user defined attributes) are inherited from the busy version. The key of the generated ASO is returned in <i>saveAso</i>. Use <i>af_dropkey</i> to free the allocated memory associated with saveAso.</p>
<p>Creating a new version in the most recent generation of a history requires reserving the update permissions by setting a lock on the most recent version (see af_lock(3)). For adding a new version to an old generation, a version lock on the most recent version of the concerned generation is needed. Subsequent calls of af_saverev for the same object history each need a new lock, as the <i>most recent version</i> becomes a new one with every call of af_saverev.</p>
<p><i>af_newgen</i> opens a new generation in a object history. The last saved version will be duplicated. This creates a new ASO, that is numbered by a new generation number (increased by 1) and the initial revision number (0). All other attributes remain unchanged. af_newgen requires a lock (see af_lock(3)) set on the ASO specified by <i>aso</i>.</p>
<p>With <i>af_setbusy</i> an application can inform AtFS, that the data file of a busy version (a busy versions data always sits in a UNIX file) has been exchanged. This is usually the case, after having reinstalled an old version to be basis for further development. The argument <i>aso</i> denotes the version, from which the new contents of the busy version was taken. <i>busyAso</i> points to the current busy version, if there is any. It may also be omitted by giving a NULL pointer. af_setbusy returns <i>prevAso</i> the key of the version that previously was set as origin of the busy version.</p>
<p><i>af_sstate</i> sets the state of the identified ASO. Only state transitions from one state to the next or previous state (according to the list below) are allowed. Possible states are:</p>
<dl> 
<dt><i>busy</i></dt> 
<dd>The version is under development and its contents may be changed.</dd> 
<dt><i>saved</i></dt> 
<dd>The version is saved and may be used for later backup.</dd> 
<dt><i>proposed</i></dt> 
<dd>The version has been submitted for publication by the developer but still needs formal approval by a quality assurance board to become publicly visible and accessible in the official database.</dd> 
<dt><i>published</i></dt> 
<dd>The version has passed the formal approval and is now accessible to every member of the project. It is not yet accessed and may therefore be withdrawn if necessary.</dd> 
<dt><i>accessed</i></dt> 
<dd>The version has been published, and is now accessed by some members of the project.</dd> 
<dt><i>frozen</i></dt> 
<dd>The version may be part of a system configuration that has been released to the outside world. This means it must, under no circumstances, be destroyed.</dd>
</dl>
<p><i>af_svnum</i> sets the version number of the identified ASO to the given generation (<i>gen</i>) and revision (<i>rev</i>) number. The version number of source objects can only be increased - the version number of derived objects can be set to any value. af_svnum requires a lock (see af_lock(3)) set on the ASO specified by <i>aso</i>.</p>
<p><i>af_predsucc</i> returns the predecessor or successor version of <i>inAso</i>. The result is passed in the buffer <i>outAso</i>. The value for the <i>mode</i> parameter may be one of the following</p>
<dl> 
<dt>AF_LOGICAL_SUCC</dt> 
<dd>logical successor AF_LOGICAL_PRED logical predecessor AF_PHYSICAL_SUCC physical successor AF_PHYSICAL_PRED physical predecessor</dd>
</dl> <h2>SEE ALSO</h2>
<p>af_intro (3), af_lock(3)</p> <h2>DIAGNOSTICS</h2>
<p>Upon error, -1 is returned and <i>af_errno</i> is set to the corresponding error number</p> <h2>BUGS</h2>
<p>Due to limitations in the UNIX filesystem, only the creator (author) of a derived object may save ASOs to a derived object cache.</p>
<p>Empty files cannot be inserted in a derived object cache.</p>
<p>The modes AF_LOGICAL_PRED and AF_LOGICAL_SUCC for af_predsucc are not yet impelmented.</p>
