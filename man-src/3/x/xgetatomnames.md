---
title: "xgetatomnames(3)"
name: "xgetatomnames"
section: "3"
letter: "x"
url: "/docs/linux/man/3-xgetatomnames/"
description: "XInternAtom, XInternAtoms, XGetAtomName, XGetAtomNames – create or return atom names"
---

<p>XInternAtom, XInternAtoms, XGetAtomName, XGetAtomNames – create or return atom names</p> <h2>SYNTAX</h2>
<p>Atom XInternAtom(Display *<i>display</i>, _Xconst char *<i>atom_name</i>, Bool <i>only_if_exists</i>);</p>
<p>Status XInternAtoms(Display *<i>display</i>, char **<i>names</i>, int <i>count</i>, Bool <i>only_if_exists</i>, Atom *<i>atoms_return</i>);</p>
<p>char *XGetAtomName(Display *<i>display</i>, Atom <i>atom</i>);</p>
<p>Status XGetAtomNames(Display *<i>display</i>, Atom *<i>atoms</i>, int <i>count</i>, char **<i>names_return</i>);</p> <h2>ARGUMENTS</h2>
<dl> 
<dt><i>atom</i></dt> 
<dd>Specifies the atom for the property name you want returned.</dd> 
<dt><i>atoms</i></dt> 
<dd>Specifies the array of atoms.</dd> 
<dt><i>atom_name</i></dt> 
<dd>Specifies the name associated with the atom you want returned.</dd> 
<dt><i>atoms_return</i></dt> 
<dd>Returns the atoms.</dd> 
<dt><i>count</i></dt> 
<dd>Specifies the number of atom names in the array.</dd> 
<dt><i>display</i></dt> 
<dd>Specifies the connection to the X server.</dd> 
<dt><i>names</i></dt> 
<dd>Specifies the array of atom names.</dd> 
<dt><i>names_return</i></dt> 
<dd>Returns the atom names.</dd> 
<dt><i>only_if_exists</i></dt> 
<dd>Specifies a Boolean value that indicates whether the atom must be created.</dd>
</dl> <h2>DESCRIPTION</h2>
<p>The <b>XInternAtom</b> function returns the atom identifier associated with the specified atom_name string. If only_if_exists is <b>False</b>, the atom is created if it does not exist. Therefore, <b>XInternAtom</b> can return <b>None</b>. If the atom name is not in the Host Portable Character Encoding, the result is implementation-dependent. Uppercase and lowercase matter; the strings “thing”, “Thing”, and “thinG” all designate different atoms. The atom will remain defined even after the client's connection closes. It will become undefined only when the last connection to the X server closes.</p>
<p><b>XInternAtom</b> can generate <b>BadAlloc</b> and <b>BadValue</b> errors.</p>
<p>The <b>XInternAtoms</b> function returns the atom identifiers associated with the specified names. The atoms are stored in the atoms_return array supplied by the caller. Calling this function is equivalent to calling <b>XInternAtom</b> for each of the names in turn with the specified value of only_if_exists, but this function minimizes the number of round-trip protocol exchanges between the client and the X server.</p>
<p>This function returns a nonzero status if atoms are returned for all of the names; otherwise, it returns zero.</p>
<p><b>XInternAtoms</b> can generate <b>BadAlloc</b> and <b>BadValue</b> errors.</p>
<p>The <b>XGetAtomName</b> function returns the name associated with the specified atom. If the data returned by the server is in the Latin Portable Character Encoding, then the returned string is in the Host Portable Character Encoding. Otherwise, the result is implementation-dependent. To free the resulting string, call <b>XFree</b>.</p>
<p><b>XGetAtomName</b> can generate a <b>BadAtom</b> error.</p>
<p>The <b>XGetAtomNames</b> function returns the names associated with the specified atoms. The names are stored in the names_return array supplied by the caller. Calling this function is equivalent to calling <b>XGetAtomName</b> for each of the atoms in turn, but this function minimizes the number of round-trip protocol exchanges between the client and the X server.</p>
<p>This function returns a nonzero status if names are returned for all of the atoms; otherwise, it returns zero.</p>
<p><b>XGetAtomNames</b> can generate a <b>BadAtom</b> error.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt><b>BadAlloc</b></dt> 
<dd>The server failed to allocate the requested resource or server memory.</dd> 
<dt><b>BadAtom</b></dt> 
<dd>A value for an Atom argument does not name a defined Atom.</dd> 
<dt><b>BadValue</b></dt> 
<dd>Some numeric value falls outside the range of values accepted by the request. Unless a specific range is specified for an argument, the full range defined by the argument's type is accepted. Any argument defined as a set of alternatives can generate this error.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-xfree/">XFree</a></b>(3), <b><a href="/docs/linux/man/3-xgetwindowproperty/">XGetWindowProperty</a></b>(3) <br/> <i>Xlib - C Language X Interface</i></p>
