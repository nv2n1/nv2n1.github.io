---
title: "plparse(1)"
name: "plparse"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plparse/"
description: "pl, pldes, plser, plmerge, plparse, pl2link – property list tools"
---

<p>pl, pldes, plser, plmerge, plparse, pl2link	- property list tools</p> <h2>SYNOPSIS</h2>
<pre><code>pldes filename(s)
plget key[morekeys]
plser [ -formatfmt ] filename(s)
plmerge [ destination-file ] [ input-file(s) ]
plparse filename(s)
pl2link input-file [ destination-file ]
pl -input [ input-file ]  -output [ destination-file ]</code></pre><h2>DESCRIPTION</h2>
<p>Property lists in GNUstep are hierarchical lists of values or attribute-value pairs. Programmatically they are represented by instances of the NSString, NSData, NSArray, or NSDictionary (most common) class (which may contain other instances of such classes). These instances can be serialized as binary objects to form a persistent representation. In addition, there are two alternative human-readable representations. The first, utilized in NeXTstep and OpenStep, utilizes a text format with equals signs expressing attribute-value bindings and set braces expressing hierarchical organization. The second, often (uninformatively) referred to as &quot;plist&quot; format, is in XML and is used by Mac OS X. The tools described here are utilities for manipulating the various persistent property list representations as files.</p>
<dl> 
<dt><b>pldes</b> <i>filename(s)</i></dt> 
<dd>Converts a binary serialised property list (class instance) to a text representation.</dd> 
<dt><b>plget</b> <i>key</i></dt> 
<dd>Reads a text representation of a dictionary in property list format as standard input, extracts the string value held in that dictionary with the specified key, and writes the result to standard output. Multiple keys may be used to extract values from nested dictionaries.</dd> 
<dt><b>plser</b> [ <i>-format format</i> ] <i>filename(s)</i></dt> 
<dd>Converts a text representation of a property list to a binary serialized representation, or to another selected format.</dd> 
<dt><b>plmerge</b> [ <i>destination-file</i> ] [ <i>input-file(s)</i> ]</dt> 
<dd>Merges text property lists into a single property list</dd> 
<dt><b>plparse</b> <i>filename(s)</i></dt> 
<dd>Checks that each file contains a valid text representation of a property list.</dd> 
<dt><b>pl2link</b> <i>input-file</i> [ <i>destination-file</i> ]</dt> 
<dd>Produces a desktop link file for KDE and Gnome for the given text representation of a property list.</dd> 
<dt><b>pl</b> <i>-input</i> [ <i>input-file</i> ]</dt> 
<dd>Takes the serialized plist represented by input-file and outputs it to standard output.</dd> 
<dt><b>pl</b> <i>-output</i> [ <i>destination-file</i> ]</dt> 
<dd>Takes a plist from standard input and serializes it into destination-file.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-defaults/">defaults</a>(1)</p>
 <h2>HISTORY</h2>
<p>Written 1999-2000.</p>
<p>This manual page first appeared in gnustep-base 1.9.2 (March 2004).</p> <h2>AUTHORS</h2>
<p><b>pldes, plget, plparse, plser</b> were written by Richard Frith-Macdonald &lt;rfm@gnu.org&gt;.</p>
<p><b>plmerge</b> was written by Jonathan Gapen &lt;jagapen@whitewater.chem.wisc.edu&gt;.</p>
<p><b>pl2link</b> was written by Fred Kiefer &lt;FredKiefer@gmx.de&gt;.</p>
<p><b>pl</b> was written by Gregory Casamento &lt;greg_casamento@yahoo.com&gt;.</p>
