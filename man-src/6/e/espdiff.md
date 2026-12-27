---
title: "espdiff(6)"
name: "espdiff"
section: "6"
letter: "e"
url: "/docs/linux/man/6-espdiff/"
description: "espdiff – apply the appropriate transformation to a set of patches"
---

<p>espdiff – apply the appropriate transformation to a set of patches</p> <h2>SYNOPSIS</h2>
<p>espdiff [--deep-brainwave-mode] [--recurse] [--compare] [file...]</p><p>espdiff {[--help] | [--version]}</p><h2>DESCRIPTION</h2>
<p><b>espdiff</b> applies the appropriate transformation to a patch or set of patches, depending on what you intend to accomplish.</p>
<p>The input patches must be “clean”: in other words they must apply without fuzz or offsets in whichever order they are meant to be applied. The exception is if you intend <b>espdiff</b> to clean them for you (good luck).</p>
<p>You may find it useful to cross your fingers while the program performs its task, or to screw your eyes tight shut while imagining it doing the right thing.</p> <h2>OPTIONS</h2>
<p><b>--deep-brainwave-mode</b></p>
<p>Probes your brain deeply in a manner that takes longer, but produces better extra sensory results.</p>
<p><b>--recurse</b></p>
<p>Recurses neural pathways throughout all parts of the brain, in some cases determining code changes you might make far off in the future. You may feel a gentle tickling sensation when using this option.</p>
<p><b>--compare</b></p>
<p>Allows the program to scan the current directory examining existing patches to determine areas of code you are likely to change again, and concentrating on these areas more closely.</p>
<p><b>--help</b></p>
<p>Display a short usage message.</p>
<p><b>--version</b></p>
<p>Display the version number of espdiff.</p> <h2>LIMITATIONS</h2>
<p>Do not use this program while sleep-walking, or before your first cup of coffee.</p>
<p>There are some cases in which it is not possible to determine what the intention of the user is. In these cases, you should construct the output you desire using an editor, and send the input files together with the desired output file to Tim Waugh &lt;twaugh@redhat.com&gt; asking for a new diff tool.</p> <h2>AUTHORS</h2>
<p><b>Tim Waugh</b> &lt;twaugh@redhat.com&gt;</p>
<p>Package maintainer</p>
<p><b>Mike Harris</b> &lt;mharris@redhat.com&gt;</p>
<p>Conceptual designer</p>
