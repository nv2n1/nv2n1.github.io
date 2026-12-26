---
title: "xtinstallallaccelerators(3)"
name: "xtinstallallaccelerators"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtinstallallaccelerators/"
description: "XtParseAcceleratorTable, XtInstallAccelerators, XtInstallAllAccelerators – managing accelerator tables"
---

<p>XtParseAcceleratorTable, XtInstallAccelerators, XtInstallAllAccelerators – managing accelerator tables</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtAccelerators XtParseAcceleratorTable(const char * <i>source</i>);</p>
<p>void XtInstallAccelerators(Widget <i>destination</i>, Widget <i>source</i>);</p>
<p>void XtInstallAllAccelerators(Widget <i>destination</i>, Widget <i>source</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>source</i></dt> 
<dd>Specifies the accelerator table to compile.</dd> 
<dt><i>destination</i></dt> 
<dd>Specifies the widget on which the accelerators are to be installed.</dd> 
<dt><i>source</i></dt> 
<dd>Specifies the widget or the root widget of the widget tree from which the accelerators are to come.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtParseAcceleratorTable</b> function compiles the accelerator table into the opaque internal representation.</p>
<p>The <b>XtInstallAccelerators</b> function installs the accelerators from source onto destination by augmenting the destination translations with the source accelerators. If the source display_accelerator method is non-NULL, <b>XtInstallAccelerators</b> calls it with the source widget and a string representation of the accelerator table, which indicates that its accelerators have been installed and that it should display them appropriately. The string representation of the accelerator table is its canonical translation table representation.</p>
<p>The <b>XtInstallAllAccelerators</b> function recursively descends the widget tree rooted at source and installs the accelerators of each widget encountered onto destination. A common use os to call <b>XtInstallAllAccelerators</b> and pass the application main window as the source.</p> <h2>SEE ALSO</h2>
<p>XtParseTranslationTable(1) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
