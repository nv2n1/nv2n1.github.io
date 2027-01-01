---
title: "pomigrate2(1)"
name: "pomigrate2"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pomigrate2/"
description: "pomigrate2 – Migrates PO files from an old version using new POT files."
---

<p>pomigrate2 – Migrates PO files from an old version using new POT files.</p> <h2>SYNOPSIS</h2>
<p>pomigrate [options] from to new-templates</p><p>Where from is a directory of existing PO files, to is the directory where the migrated PO files will be stored, and new-templates is the directory that contains the PO Template files.</p><h2>DESCRIPTION</h2>
<p><b>pomigrate2</b> aims to move an existing translation to a new version based on updated PO Template files automatically without user intervention. Therefore it is ideal for when you are migrating many languages or migrating from related but divergent products eg Mozilla to Firefox.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-F</b>, <b>--use-fuzzy-matching</b></dt> 
<dd>use fuzzy algorithms when merging to attempt to match strings</dd> 
<dt><b>-C</b>, <b>--use-compendium</b></dt> 
<dd>create and use a compendium built from the migrating files</dd> 
<dt><b>-C</b>, <b>--use-compendium</b>=<i>some-compendium.po</i></dt> 
<dd>use an external compendium during the migration</dd> 
<dt><b>--no-wrap</b></dt> 
<dd>do not wrap long lines</dd> 
<dt><b>--locale</b></dt> 
<dd>set locale for newly born files</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>suppress most output</dd> 
<dt><b>-p</b>, <b>--pot2po</b></dt> 
<dd>use <b><a href="/docs/linux/man/1-pot2po/">pot2po</a></b>(1) instead of <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1) to migrate (you cannot use compendia)</dd>
</dl> <h2>OPERATION</h2>
<p><b>pomigrate2</b> makes use of the Gettext tools <b>msgmerge</b> or Translate Toolkits <b>pot2po</b> to perform its merging tasks.</p>
<p>It firstly finds all files with the same name and location in the <i>from</i> directory as in the <i>new-template</i> directory and copies these to the <i>to</i> directory. If there is no file in the <i>from</i> directory to match one needed by the <i>new-template</i> directory then it will <b><a href="/docs/linux/man/1-msgcat/">msgcat</a></b>(1) all files in the <i>from</i> directory with the same name and copy them to the correct destination in the <i>to</i> directory. If all of that fails then <b><a href="/docs/linux/man/1-msginit/">msginit</a></b>(1) is used to initialise any missing PO files.</p>
<p>Lastly all the files in &lt;to&gt; are merged using <b><a href="/docs/linux/man/1-msgmerge/">msgmerge</a></b>(1) or <b><a href="/docs/linux/man/1-pot2po/">pot2po</a></b>(1). This process updates the files to match the layout and messages in <i>new-templates</i>. Optionally, by using <b>--use-compendium</b>, a compendium of all the translations in <i>from</i> can be created to be used in the final merge process.</p> <h2>BUGS</h2>
<p>None known</p>
