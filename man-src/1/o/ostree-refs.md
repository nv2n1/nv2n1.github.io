---
title: "ostree-refs(1)"
name: "ostree-refs"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ostree-refs/"
description: "ostree-refs – List refs"
---

<p>ostree-refs – List refs</p> <h2>SYNOPSIS</h2>
<p>ostree refs [OPTIONS...] [PREFIX]</p><p>ostree refs {EXISTING} {--create=NEWREF}</p><h2>DESCRIPTION</h2>
<p>Lists all refs available on the host. If specified, PREFIX assigns the refspec prefix; default prefix is null, which lists all refs. This command can also be used to create or delete refs.</p> <h2>OPTIONS</h2>
<p><b>--list</b></p>
<p>For historical reasons, refs without this option will strip the specified prefix from the output. Normally, one wants to see the full ref, so providing this option ensures the refs are printed in full, rather than truncated.</p>
<p><b>--create</b>=NEWREF</p>
<p>Create a ref pointing to the commit EXISTING. NEWREF must not already exist, and EXISTING must be an existing commit. More than one ref can point to the same commit.</p>
<p><b>--delete</b></p>
<p>Delete refs which match PREFIX, rather than listing them. If you are trying to reclaim space, you will then need to <b>ostree prune</b> or <b>ostree admin cleanup</b>.</p>
<p><b>--revision</b>, <b>-r</b></p>
<p>When listing refs, also print their revisions. The revisions will be separated by a tab character.</p>
<p><b>--alias</b>, <b>-A</b></p>
<p>If used with <b>--create</b>, create an alias. Otherwise just list aliases.</p>
<p><b>--collections</b>, <b>-c</b></p>
<p>Enable interactions with refs using the combination of their collection IDs and ref names. When listing refs, this changes the output format to include collection IDs, and enables listing remote mirrored refs.</p><p>When creating refs, the refspec value passed to the <b>--create</b> option is treated as COLLECTION-ID:REF-NAME and a mirrored ref is created. (This is an abuse of the refspec syntax.)</p>
<p>When deleting refs, all refs whose collection ID equals PREFIX are deleted.</p> <p><b>--force</b></p>
<p>When creating NEWREF with <b>--create</b>, allow an existing ref to be updated instead of erroring.</p> <h2>EXAMPLE</h2>
<p><b>$ ostree refs</b></p>
 <pre>        my-branch
        gnome-ostree/buildmain/x86_64-runtime</pre>
