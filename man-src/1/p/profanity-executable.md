---
title: "profanity-executable(1)"
name: "profanity-executable"
section: "1"
letter: "p"
url: "/docs/linux/man/1-profanity-executable/"
description: "/executable – the Profanity /executable command."
---

<p>/executable – the Profanity /executable command.</p>
 <h2>DESCRIPTION</h2>
<p>Configure executable that should be called upon a certain command.</p>
 <h2>SYNOPSIS</h2>
<p>/executable avatar set &lt;cmdtemplate&gt;</p><p>/executable avatar default</p><p>/executable urlopen set &lt;cmdtemplate&gt;</p><p>/executable urlopen default</p><p>/executable urlsave set &lt;cmdtemplate&gt;</p><p>/executable urlsave default</p><p>/executable editor set &lt;cmdtemplate&gt;</p><p>/executable editor default</p><p>/executable vcard_photo set &lt;cmdtemplate&gt;</p><p>/executable vcard_photo default</p><h2>ARGUMENTS</h2>
<p><b>avatar set</b></p>
<p>Set executable that is run by /avatar open. Use your favorite image viewer.</p>
<p><b>avatar default</b></p>
<p>Restore to default settings.</p>
<p><b>urlopen set</b></p>
<p>Set executable that is run by /url open. Takes a command template that replaces %u and %p with the URL and path respectively.</p>
<p><b>urlopen default</b></p>
<p>Restore to default settings.</p>
<p><b>urlsave set</b></p>
<p>Set executable that is run by /url save. Takes a command template that replaces %u and %p with the URL and path respectively.</p>
<p><b>urlsave default</b></p>
<p>Use the built-in download method for saving.</p>
<p><b>editor set</b></p>
<p>Set editor to be used with /editor. Needs a terminal editor or a script to run a graphical editor.</p>
<p><b>editor default</b></p>
<p>Restore to default settings.</p>
<p><b>vcard_photo set</b></p>
<p>Set executable that is run by /vcard photo open. Takes a command template that replaces %p with the path</p>
<p><b>vcard_photo default</b></p>
<p>Restore to default settings.</p>
 <h2>EXAMPLES</h2>
<p>/executable avatar xdg-open</p>

<p>/executable urlopen set &quot;xdg-open %u&quot;</p>

<p>/executable urlopen set &quot;firefox %u&quot;</p>

<p>/executable urlopen default</p>

<p>/executable urlsave set &quot;wget %u -O %p&quot;</p>

<p>/executable urlsave set &quot;curl %u -o %p&quot;</p>

<p>/executable urlsave default</p>

<p>/executable vcard_photo set &quot;feh %p&quot;</p>

<p>/executable editor set &quot;emacsclient -t&quot;</p>
