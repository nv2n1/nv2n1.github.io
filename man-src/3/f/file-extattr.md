---
title: "File::ExtAttr(3)"
name: "file-extattr"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file-extattr/"
description: "File::ExtAttr – Perl extension for accessing extended attributes of files"
---

<p>File::ExtAttr – Perl extension for accessing extended attributes of files</p> <h2>SYNOPSIS</h2>
<pre><code>  use File::ExtAttr ':all';
  use IO::File;
  
  # Manipulate the extended attributes of files.
  setfattr('foo.txt', 'colour', 'red') || die;
  my $colour = getfattr('bar.txt', 'colour');
  if (defined($colour))
  {
      print $colour;
      delfattr('bar.txt', 'colour');
  }
  
  # Manipulate the extended attributes of a file via a file handle.
  my $fh = new IO::File('&lt;foo.txt') || die;
  setfattr($fh, 'colour', 'red') || die;
  
  $fh = new IO::File('&lt;bar.txt') || die;
  $colour = getfattr($fh, 'colour');
  if (defined($colour))
  {
      print $colour;
      delfattr($fh, 'colour');
  }
  # List attributes in the default namespace.
  print "Attributes of bar.txt:\n";
  foreach (listfattr($fh))
  {
    print "\t$_\n";
  }
  # Examine attributes in a namespace-aware manner.
  my @namespaces = listfattrns($fh);
  foreach my $ns (@namespaces)
  {
    print "Attributes in namespace '$ns': ";
    my @attrs = listfattr($fh, { namespace =&gt; $ns });
    print join(',', @attrs)."\n";
  }</code></pre><h2>DESCRIPTION</h2>
<p>File::ExtAttr is a Perl module providing access to the extended attributes of files.</p>
<p>Extended attributes are metadata associated with a file. Examples are access control lists (ACLs) and other security parameters. But users can add their own key=value pairs.</p>
<p>Extended attributes may not be supported by your operating system. This module is aimed at Linux, Unix or Unix-like operating systems (e.g.: Mac OS X, FreeBSD, NetBSD, Solaris).</p>
<p>Extended attributes may also not be supported by your filesystem or require special options to be enabled for a particular filesystem. E.g.:</p>

<pre>  mount -o user_xattr /dev/hda1 /some/path
</pre> <h3>Supported OSes</h3>
<dl> 
<dt>Linux</dt> 
 
<dt>Mac OS X</dt> 
 
<dt>FreeBSD 5.0 and later</dt> 
 
<dt>NetBSD 4.0 and later</dt> 
 
<dt>Solaris 10 and later</dt> 

</dl> <h3>Unsupported OSes</h3>
<dl> 
<dt>OpenBSD</dt> 

</dl> <h3>Namespaces</h3>
<p>Some implementations of extended attributes support namespacing. In those implementations, the attribute is referred to by namespace and attribute name.</p>
<dl> 
<dt>Linux</dt> 
<dd>The primary namespaces are &quot;user&quot; for user programs; &quot;security&quot;, &quot;system&quot; and &quot;trusted&quot; for file security/access-control. See &lt;http://www.die.net/doc/linux/man/man5/attr.5.html&gt; for more details. <p>Namespaces on Linux are described by a string, but only certain values are supported by filesystems. In general &quot;user&quot;, &quot;security&quot;, &quot;system&quot; and &quot;trusted&quot; are supported, by others may be supported -- e.g.: &quot;os2&quot; on JFS. File::Extattr will be able to access any of these.</p> </dd> 
<dt>FreeBSD, NetBSD</dt> 
<dd>*BSD have two namespaces: &quot;user&quot; and &quot;system&quot;. <p>Namespaces on *BSD are described by an integer. File::ExtAttr will only be able to access attributes in &quot;user&quot; and &quot;system&quot;.</p> </dd> 
<dt>Mac OS X</dt> 
<dd>OS X has no support for namespaces.</dd> 
<dt>Solaris</dt> 
<dd>Solaris has no support for namespaces.</dd>
</dl> <h3>Flags</h3>
<p>The functions take a hash reference as their final parameter, which can specify flags to modify the behaviour of the functions. The flags specific to a function are documented in the function's description.</p>
<p>All functions support a &quot;namespace&quot; flag. E.g.:</p>

<pre>  use File::ExtAttr ':all';
  use IO::File;
  
  # Manipulate the extended attributes of files.
  setfattr('foo.txt', 'colour', 'red') || die;
  my $colour = getfattr('bar.txt', 'colour', { namespace =&gt; 'user');
</pre>
<p>If no namespace is specified, the default namespace will be used. On Linux and *BSD the default namespace will be &quot;user&quot;.</p> <h2>METHODS</h2>
<dl> 
<dt>getfattr([$filename | $filehandle], $attrname, [\%flags])</dt> 
<dd>Return the value of the attribute named $attrname for the file named $filename or referenced by the open filehandle $filehandle (which should be an IO::Handle or subclass thereof). <p>If no attribute is found, returns &quot;undef&quot;. Otherwise gives a warning.</p> </dd> 
<dt>setfattr([$filename | $filehandle], $attrname, $attrval, [\%flags])</dt> 
<dd>Set the attribute named $attrname with the value $attrval for the file named $filename or referenced by the open filehandle $filehandle (which should be an IO::Handle or subclass thereof). <p>%flags allows control of whether the attribute should be created or should replace an existing attribute's value. If the key &quot;create&quot; is true, setfattr will fail if the attribute already exists. If the key &quot;replace&quot; is true, setfattr will fail if the attribute does not already exist. If neither is specified, then the attribute will be created (if necessary) or silently replaced.</p> <p>If the attribute could not be set, a warning is issued.</p> <p>Note that &quot;create&quot; cannot be implemented in a race-free manner on *BSD. If your code relies on the &quot;create&quot; behaviour, it may be insecure on *BSD.</p> </dd> 
<dt>delfattr([$filename | $filehandle], $attrname, [\%flags])</dt> 
<dd>Delete the attribute named $attrname for the file named $filename or referenced by the open filehandle $filehandle (which should be an IO::Handle or subclass thereof). <p>Returns true on success, otherwise false and a warning is issued.</p> </dd> 
<dt>listfattr([$filename | $filehandle], [\%flags])</dt> 
<dd>Return an array of the attributes on the file named $filename or referenced by the open filehandle $filehandle (which should be an IO::Handle or subclass thereof). <p>Returns undef on failure and $! will be set.</p> </dd> 
<dt>listfattrns([$filename | $filehandle], [\%flags])</dt> 
<dd>Return an array containing the namespaces of attributes on the file named $filename or referenced by the open filehandle $filehandle (which should be an IO::Handle or subclass thereof). <p>Returns undef on failure and $! will be set.</p> </dd>
</dl> <h2>EXPORT</h2>
<p>None by default.</p>
<p>You can request that &quot;getfattr&quot;, &quot;setfattr&quot;, &quot;delfattr&quot; and &quot;listfattr&quot; be exported using the tag &quot;:all&quot;.</p> <h3>Exportable constants</h3>
<p>None</p> <h2>BUGS</h2>
<p>You cannot set empty attributes on Mac OS X 10.4 and earlier. This is a bug in Darwin, rather than File::ExtAttr.</p> <h2>SEE ALSO</h2>
<p>The latest version of this software should be available from its home page: &lt;http://sourceforge.net/projects/file-extattr/&gt;</p>
<p>OS2::ExtAttr provides access to extended attributes on OS/2.</p>
<p>Eiciel, &lt;http://rofi.pinchito.com/eiciel/&gt;, is an access control list (ACL) editor for GNOME; the ACLs are stored in extended attributes.</p>
<p>Various low-level APIs exist for manipulating extended attributes:</p>
<dl> 
<dt>Linux</dt> 
<dd><b>getattr</b>(2), <b><a href="/docs/linux/man/5-attr/">attr</a></b>(5) <p>&lt;http://www.die.net/doc/linux/man/man2/getxattr.2.html&gt;</p> <p>&lt;http://www.die.net/doc/linux/man/man5/attr.5.html&gt;</p> </dd> 
<dt>OpenBSD</dt> 
<dd>OpenBSD 3.7 supported extended attributes, although support was never built into the default GENERIC kernel. Its support was documented in the &quot;extattr&quot; man page: <p>&lt;http://www.openbsd.org/cgi-bin/man.cgi?query=extattr_get_file&amp;apropos=0&amp;sektion=0&amp;manpath=OpenBSD+Current&amp;arch=i386&amp;format=html&gt;</p> <p>Support was removed in OpenBSD 3.8 -- see the CVS history for the include file &quot;sys/extattr.h&quot;.</p> <p>&lt;http://www.openbsd.org/cgi-bin/cvsweb/src/sys/sys/Attic/extattr.h&gt;</p> </dd> 
<dt>FreeBSD</dt> 
<dd>FreeBSD &gt;= 5.0 supports extended attributes. <p><b><a href="/docs/linux/man/2-extattr/">extattr</a></b>(2)</p> <p>&lt;http://www.freebsd.org/cgi/man.cgi?query=extattr&amp;sektion=2&amp;apropos=0&amp;manpath=FreeBSD+6.0-RELEASE+and+Ports&gt;</p> </dd> 
<dt>NetBSD</dt> 
<dd>NetBSD &gt;= 3.0 supports extended attributes, but you'll need to use NetBSD &gt;= 4.0 to get UFS filesystem support for them. <p>&lt;http://netbsd.gw.com/cgi-bin/man-cgi?extattr_get_file+2+NetBSD-current&gt;</p> <p>&lt;http://www.netbsd.org/Changes/changes-4.0.html#ufs&gt;</p> </dd> 
<dt>Mac OS X</dt> 
<dd><b><a href="/docs/linux/man/2-getxattr/">getxattr</a></b>(2) <p>&lt;http://developer.apple.com/documentation/Darwin/Reference/ManPages/man2/getxattr.2.html&gt;</p> <p>&lt;http://arstechnica.com/reviews/os/macosx-10.4.ars/7&gt;</p> </dd> 
<dt>Solaris</dt> 
<dd>attropen(3C), <b>fsattr</b>(5) <p>&lt;http://docsun.cites.uiuc.edu/sun_docs/C/solaris_9/SUNWaman/hman3c/attropen.3c.html&gt;</p> <p>&lt;http://docsun.cites.uiuc.edu/sun_docs/C/solaris_9/SUNWaman/hman5/fsattr.5.html&gt;</p> <p>Solaris also has extensible system attributes, which are used by Solaris's CIFS support on ZFS, and have a confusingly similar name to extended file attributes. These system attributes are stored in extended file attributes called SUNWattr_ro and SUNWattr_rw. See PSARC 2007/315 for more details:</p> <p>&lt;http://opensolaris.org/os/community/arc/caselog/2007/315/spec-final-txt/&gt;</p> </dd>
</dl> <h2>AUTHOR</h2>
<p>Kevin M. Goess, &lt;kgoess@ensenda.com&gt;</p>
<p>Richard Dawe, &lt;richdawe@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>Copyright (C) 2005 by Kevin M. Goess</p>
<p>Copyright (C) 2005, 2006, 2007, 2008 by Richard Dawe</p>
<p>This library is free software; you can redistribute it and/or modify it under the same terms as Perl itself, either Perl version 5.8.5 or, at your option, any later version of Perl 5 you may have available.</p>
