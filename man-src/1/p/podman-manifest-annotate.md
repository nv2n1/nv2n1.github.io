---
title: "podman-manifest-annotate(1)"
name: "podman-manifest-annotate"
section: "1"
letter: "p"
url: "/docs/linux/man/1-podman-manifest-annotate/"
description: "podman-manifest-annotate – Add and update information about an image or artifact in a manifest list or image index"
---

<p>podman-manifest-annotate – Add and update information about an image or artifact in a manifest list or image index</p>
 <h2>SYNOPSIS</h2>
<pre><code>podman manifest annotate [options] listnameorindexname imagemanifestdigestorimageorartifactname</code></pre><h2>DESCRIPTION</h2>
<p>Adds or updates information about an image or artifact included in a manifest list or image index.</p>
 <h2>OPTIONS</h2> <h3><b>--annotation</b>=<i>annotation=value</i></h3>
<p>Set an annotation on the entry for the specified image or artifact.</p>

<p>If <b>--index</b> is also specified, sets the annotation on the entire image index.</p>
 <h3><b>--arch</b>=<i>architecture</i></h3>
<p>Override the architecture which the list or index records as a requirement for the image. This is usually automatically retrieved from the image's configuration information, so it is rarely necessary to use this option.</p>
 <h3><b>--features</b>=<i>feature</i></h3>
<p>Specify the features list which the list or index records as requirements for the image. This option is rarely used.</p>
 <h3><b>--index</b></h3>
<p>Treats arguments to the <b>--annotation</b> option as annotation values to be set on the image index itself rather than on an entry in the image index. Implied for <b>--subject</b>.</p>
 <h3><b>--os</b>=<i>OS</i></h3>
<p>Override the OS which the list or index records as a requirement for the image. This is usually automatically retrieved from the image's configuration information, so it is rarely necessary to use this option.</p>
 <h3><b>--os-features</b>=<i>feature</i></h3>
<p>Specify the OS features list which the list or index records as requirements for the image. This option is rarely used.</p>
 <h3><b>--os-version</b>=<i>version</i></h3>
<p>Specify the OS version which the list or index records as a requirement for the image. This option is rarely used.</p>
 <h3><b>--subject</b>=<i>imageName</i></h3>
<p>Set the <i>subject</i> field in the image index to mark the image index as being associated with the specified image in some way. An image index can only be associated with, at most, one subject.</p>
 <h3><b>--variant</b></h3>
<p>Specify the variant which the list or index records for the image. This option is typically used to distinguish between multiple entries which share the same architecture value, but which expect different versions of its instruction set.</p>
 <h2>EXAMPLES</h2>
<p>Update arch and variant information to specified manifest list for image:</p>

<pre>podman manifest annotate --arch arm64 --variant v8 mylist:v1.11 sha256:59eec8837a4d942cc19a52b8c09ea75121acc38114a2c68b98983ce9356b8610
07ec8dc22b5dba3a33c60b68bce28bbd2b905e383fdb32a90708fa5eeac13a07: sha256:59eec8837a4d942cc19a52b8c09ea75121acc38114a2c68b98983ce9356b8610
</pre>
 <h2>SEE ALSO</h2>
<p><b>podman(1)</b>, <b>podman-manifest(1)</b></p>
