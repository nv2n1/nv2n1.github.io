---
title: "xtuninstalltranslations(3)"
name: "xtuninstalltranslations"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xtuninstalltranslations/"
description: "XtParseTranslationTable, XtAugmentTranslations, XtOverrideTranslations, XtUninstallTranslations – manage translation tables"
---

<p>XtParseTranslationTable, XtAugmentTranslations, XtOverrideTranslations, XtUninstallTranslations – manage translation tables</p> <h2>SYNTAX</h2>
<p>#include &lt;X11/Intrinsic.h&gt;</p>
<p>XtTranslations XtParseTranslationTable(const char *<i>table</i>);</p>
<p>void XtAugmentTranslations(Widget <i>w</i>, XtTranslations <i>translations</i>);</p>
<p>void XtOverrideTranslations(Widget <i>w</i>, XtTranslations <i>translations</i>);</p>
<p>void XtUninstallTranslations(Widget <i>w</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>table</i></dt> 
<dd>Specifies the translation table to compile.</dd> 
<dt><i>translations</i></dt> 
<dd>Specifies the compiled translation table to merge in (must not be NULL).</dd> 
<dt><i>w</i></dt> 
<dd>Specifies the widget into which the new translations are to be merged or removed.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XtParseTranslationTable</b> function compiles the translation table into the opaque internal representation of type <b>XtTranslations</b>. Note that if an empty translation table is required for any purpose, one can be obtained by calling <b>XtParseTranslationTable</b> and passing an empty string.</p>
<p>The <b>XtAugmentTranslations</b> function nondestructively merges the new translations into the existing widget translations. If the new translations contain an event or event sequence that already exists in the widget's translations, the new translation is ignored.</p>
<p>The <b>XtOverrideTranslations</b> function destructively merges the new translations into the existing widget translations. If the new translations contain an event or event sequence that already exists in the widget's translations, the new translation is merged in and override the widget's translation.</p>
<p>To replace a widget's translations completely, use <b>XtSetValues</b> on the XtNtranslations resource and specify a compiled translation table as the value.</p>
<p>The <b>XtUninstallTranslations</b> function causes the entire translation table for widget to be removed.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/3-xtappaddactions/">XtAppAddActions</a>(3), <a href="/docs/linux/man/3-xtcreatepopupshell/">XtCreatePopupShell</a>(3), <a href="/docs/linux/man/3-xtparseacceleratortable/">XtParseAcceleratorTable</a>(3), <a href="/docs/linux/man/3-xtpopup/">XtPopup</a>(3) <br/> <i>X Toolkit Intrinsics - C Language Interface</i> <br/> <i>Xlib - C Language X Interface</i></p>
