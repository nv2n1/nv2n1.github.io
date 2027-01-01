---
title: "Glib::version(3)"
name: "glib-version"
section: "3"
letter: "g"
url: "/docs/linux/man/3-glib-version/"
description: "Glib::version – Library Versioning Utilities"
---

<p>Glib::version – Library Versioning Utilities</p> <h2>SYNOPSIS</h2>
<pre><code>  # require at least version 1.021 of the Glib module
  use Glib '1.021';
  # g_set_application_name() was introduced in GLib 2.2.0, and
  # first supported by version 1.040 of the Glib Perl module.
  if ($Glib::VERSION &gt;= 1.040 and Glib-&gt;CHECK_VERSION (2,2,0)) {
     Glib::set_application_name ('My Cool Program');
  }</code></pre><h2>DESCRIPTION</h2>
<p>Both the Glib module and the GLib C library are works-in-progress, and their interfaces grow over time. As more features are added to each, and your code uses those new features, you will introduce version-specific dependencies, and naturally, you'll want to be able to code around them. Enter the versioning API.</p>
<p>For simple Perl modules, a single version number is sufficient; however, Glib is a binding to another software library, and this introduces some complexity. We have three versions that fully specify the API available to you.</p>
<dl> 
<dt>Perl Bindings Version</dt> 
<dd>Perl modules use a version number, and Glib is no exception. <i>$Glib::VERSION</i><i></i> is the version of the current Glib module. By ad hoc convention, gtk2-perl modules generally use version numbers in the form x.yyz, where even yy values denote stable releases and z is a patchlevel.  <pre>   $Glib::VERSION
   use Glib 1.040; # require at least version 1.040
    </pre> </dd> 
<dt>Compile-time (&quot;Bound&quot;) Library Version</dt> 
<dd>This is the version of the GLib C library that was available when the Perl module was compiled and installed. These version constants are equivalent to the version macros provided in the GLib C headers. GLib uses a major.minor.micro convention, where even minor versions are stable. (gtk2-perl does not officially support unstable versions.)  <pre>   Glib::MAJOR_VERSION
   Glib::MINOR_VERSION
   Glib::MICRO_VERSION
   Glib-&gt;CHECK_VERSION($maj,$min,$mic)
    </pre> </dd> 
<dt>Run-time (&quot;Linked&quot;) Library Version</dt> 
<dd>This is the version of the GLib C library that is available at run time; it may be newer than the compile-time version, but should never be older. These are equivalent to the version variables exported by the GLib C library.  <pre>   Glib::major_version
   Glib::minor_version
   Glib::micro_version
    </pre> </dd>
</dl> <h3>Which one do I use when?</h3>
<p>Where do you use which version? It depends entirely on what you're doing. Let's explain by example:</p>
<dl> 
<dt>o Use the Perl module version for bindings support issues</dt> 
<dd>You need to register a new enum for use as the type of an object property. This is something you can do with all versions of the underlying C library, but which wasn't supported in the Glib Perl module until $Glib::VERSION &gt;= 1.040.</dd> 
<dt>o Use the bound version for library features</dt> 
<dd>You want to call Glib::set_application_name to set a human-readable name for your application (which is used by various parts of Gtk2 and Gnome2). <b>g_set_application_name()</b> (the underlying C function) was added in version 2.2.0 of glib, and support for it was introduced into the Glib Perl module in Glib version 1.040. However, you can build the Perl module against any stable 2.x.x version of glib, so you might not have that function available even if your Glib module is new enough! <br/> Thus, you need to check two things to see if the this function is available:  <pre>   if ($Glib::VERSION &gt;= 1.040 &amp;&amp; Glib-&gt;CHECK_VERSION (2,2,0)) {
       # it's available, and we can call it!
       Glib::set_application_name ('My Cool Application');
   }
    </pre> <p>Now what happens if you installed the Perl module when your system had glib 2.0.6, and you upgraded glib to 2.4.1? Wouldn't <b>g_set_application_name()</b> be available? Well, it's there, under the hood, but the bindings were compiled when it wasn't there, so you won't be able to call it! That's why we check the &quot;bound&quot; or compile-time version. By the way, to enable support for the new function, you'd need to reinstall (or upgrade) the Perl module.</p> </dd> 
<dt>o Use the linked version for runtime work-arounds</dt> 
<dd>Suppose there's a function whose API did not change, but whose implementation had a bug in one version that was fixed in another version. To determine whether you need to apply a workaround, you would check the version that is actually being used at runtime.  <pre>   if (Glib::major_version == 2 &amp;&amp;
       Glib::minor_version == 2 &amp;&amp;
       Glib::micro_version == 1) {
      # work around bug that exists only in glib 2.2.1.
   }
    </pre> <p>In practice, such situations are very rare.</p> </dd>
</dl> <h2>METHODS</h2> <h3>boolean = Glib-&gt;<b>CHECK_VERSION</b> ($required_major, $required_minor, $required_micro)</h3>
<ul> <li>$required_major (integer)</li> <li>$required_minor (integer)</li> <li>$required_micro (integer)</li>
</ul>
<p>Provides a mechanism for checking the version information that Glib was compiled against. Essentially equvilent to the macro GLIB_CHECK_VERSION.</p> <h3>(MAJOR, MINOR, MICRO) = Glib-&gt;<b>GET_VERSION_INFO</b></h3>
<p>Shorthand to fetch as a list the glib version for which Glib was compiled. See &quot;Glib::MAJOR_VERSION&quot;, etc.</p> <h3>integer = Glib::MAJOR_VERSION</h3>
<p>Provides access to the version information that Glib was compiled against. Essentially equivalent to the #define's GLIB_MAJOR_VERSION.</p> <h3>integer = Glib::MICRO_VERSION</h3>
<p>Provides access to the version information that Glib was compiled against. Essentially equivalent to the #define's GLIB_MICRO_VERSION.</p> <h3>integer = Glib::MINOR_VERSION</h3>
<p>Provides access to the version information that Glib was compiled against. Essentially equivalent to the #define's GLIB_MINOR_VERSION.</p> <h3>integer = Glib::major_version</h3>
<p>Provides access to the version information that Glib is linked against. Essentially equivalent to the global variable glib_major_version.</p> <h3>integer = Glib::micro_version</h3>
<p>Provides access to the version information that Glib is linked against. Essentially equivalent to the global variable glib_micro_version.</p> <h3>integer = Glib::minor_version</h3>
<p>Provides access to the version information that Glib is linked against. Essentially equivalent to the global variable glib_minor_version.</p> <h2>SEE ALSO</h2>
<p>Glib</p> <h2>COPYRIGHT</h2>
<p>Copyright (C) 2003-2011 by the gtk2-perl team.</p>
<p>This software is licensed under the LGPL. See Glib for a full notice.</p>
