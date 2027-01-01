---
title: "Tk::tkvars(3)"
name: "tk-tkvars"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tk-tkvars/"
description: "Tk::tkvars – Variables used or set by Tk"
---

<p>Tk::tkvars – Variables used or set by Tk</p> <h2>DESCRIPTION</h2>
<p>The following perl variables are either set or used by Tk at various times in its execution. (For a list of variables used by perl see perlvar.)</p>
<dl> 
<dt><b>$Tk::library</b><b></b></dt> 
<dd>This variable holds the file name for a directory containing the modules related to Tk. These modules include an initialization file that is normally processed whenever a Tk application starts up, plus other files containing procedures that implement default behaviors for widgets. The initial value of <b>$Tk::library</b><b></b> is set when Tk is added to an interpreter; this is done by searching searching for a directory named Tk in the directory where the file <i>Tk.pm</i>, or the first directory <i>Tk</i> in @INC. <p>The <b>TK_LIBRARY</b> environment variable used by Tcl/Tk is not supported by perl/Tk. Please use @INC to change where modules are searched.</p> <p><b>Note:</b> This is Tcl remnant. With perl it makes more sense to use @INC and %INC).</p> </dd> 
<dt><b>$Tk::patchLevel</b><b></b></dt> 
<dd>Contains a decimal integer giving the current patch level for Tk. The patch level is incremented for each new release or patch, and it uniquely identifies an official version of Tk. <p><b>Note:</b> this is Tcl remnant. With perl it makes more sense to use <b>$Tk::VERSION</b><b></b> described below.</p> </dd> 
<dt><b>$Tk::strictMotif</b><b></b></dt> 
<dd>This variable is set to zero by default. If an application sets it to one, then Tk attempts to adhere as closely as possible to Motif look-and-feel standards. For example, active elements such as buttons and scrollbar sliders will not change color when the pointer passes over them.</dd> 
<dt><b>$Tk::VERSION</b><b></b></dt> 
<dd>The variable holds the current version number of the perl/Tk release in the form <i>major</i>.<i>minor</i>. <i>Major</i> and <i>minor</i> are integers. <p>The <i>major</i> version number shows on which Tcl/Tk release perl/Tk is based. E.g., <b>402</b> means based on Tcls Tk 4.2. (Patchlevel of Tcls Tk are not incorporated because perl/Tk tended to be ``<i>ahead</i>'' of them on some fixes and behind on others. The first digest of the major version number increases in any Tk release that includes changes that are not backward compatible (i.e. whenever existing perl/Tk applications and scripts may have to change to work with the new release).</p> <p>The <i>minor</i> version depends on perl/Tk only. It uses the 'even'='stable', 'odd'='experimental' scheme that linux uses:</p>  <pre> .0xx  - inherently 'alpha'
 .1xx  - experimental 'beta'
 .2xx  - stable
 .3xx  - experimental
 .4xx  - stable
 ...
    </pre> <p>The minor version number increases with each new release of Tk, except that it resets to zero whenever the major version number changes.</p> </dd> 
<dt><b>$Tk::version</b><b></b></dt> 
<dd>The variable holds the current version number of the Tk library in the form <i>major</i>.<i>minor</i>. <i>Major</i> and <i>minor</i> are integers. The major version number increases in any Tk release that includes changes that are not backward compatible (i.e. whenever existing Tk applications and scripts may have to change to work with the new release). The minor version number increases with each new release of Tk, except that it resets to zero whenever the major version number changes. <p><b>Note:</b> this is Tcl remnant. With perl it makes more sense to use <b>$Tk::VERSION</b><b></b> described above.</p> </dd>
</dl> <h2>KEYWORDS</h2>
<p>variables, version</p>
