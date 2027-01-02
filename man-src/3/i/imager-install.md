---
title: "Imager::Install(3)"
name: "imager-install"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-install/"
description: "Imager::Install – installation notes for Imager"
---

<p>Imager::Install – installation notes for Imager</p> <h2>SYNOPSIS</h2>
<pre><code>  perl Makefile.PL
  make
  make test
  make install</code></pre><h2>DESCRIPTION</h2>
<p>Assuming you have all of your required libraries in the places Imager looks, you should be able to use the standard mantra:</p>

<pre>  perl Makefile.PL
  make
  make test
  make install
</pre>
<p>to install Imager.</p>
<p>If you've installed libraries in places Imager doesn't look, you can supply extra locations either with command-line options:</p>

<pre>  perl Makefile.PL --libpath=/home/tony/local/lib --incpath=/home/tony/local/include
</pre>
<p>or with environment variables:</p>

<pre>  export IM_LIBPATH=/home/tony/local/lib IM_INCPATH=/home/tony/local/include
  perl Makefile.PL
</pre>
<p>Imager's <i>Makefile.PL</i> produces an epilogue indicating which libraries have and haven't been found, for example:</p>

<pre>  Libraries found:
    FT2
    GIF
    JPEG
    PNG
    T1
    TIFF
  Libraries *not* found:
    Win32
</pre>
<p>If a library you expect to be found isn't on this list, use the &quot;--verbose&quot; or &quot;-v&quot; option to produce way too much information from Imager's search for the libraries:</p>

<pre>  perl Makefile.PL -v
</pre>
<p>If you can't resolve this, then run</p>

<pre>  perl errep.perl
</pre>
<p>and include the (large) generated <i>report.txt</i> in your report at:</p>

<pre>  https://github.com/tonycoz/imager/issues
</pre>
<p>There are other options used to configure how Imager is built:</p>
<dl> 
<dt>&quot;--nolog&quot;</dt> 
<dd>build Imager without logging support. This will speed up Imager a little. You can also remove logging by setting the &quot;IMAGER_NOLOG&quot; environment variable to a true value.</dd> 
<dt>&quot;--coverage&quot;</dt> 
<dd>used to build Imager for &quot;gcov&quot; coverage testing. This is intended for development and also requires options supplied to &quot;make&quot;.</dd> 
<dt>&quot;--assert&quot;</dt> 
<dd>build Imager with assertions enabled.</dd> 
<dt>&quot;--tracecontext&quot;</dt> 
<dd>build Imager to trace context object management to &quot;stderr&quot; for debugging.</dd> 
<dt>&quot;--enable=feature&quot;<i>&quot;,feature&quot;</i><i> ...</i></dt> 
 
<dt>&quot;--disable=feature&quot;<i>&quot;,feature&quot;</i><i> ...</i></dt> 
<dd>Enable or disable attempting to build bundled modules. This only has an effect on modules are also available on CPAN that are bundled with Imager for historical reasons. <p>You can use &quot;--enable=none&quot; to prevent attempting to install any of the bundled modules.</p> <p>You can use either of &quot;--enable&quot; or &quot;--disable&quot; but not both.</p> </dd>
</dl> <h3>Build time environment variables</h3>
<ul> <li>&quot;IM_ENABLE&quot; - if set, a comma separated list of bundled modules to try to build. This can be set to &quot;none&quot; to build none of them. There is no environment variable corresponding to &quot;--disable&quot;.</li> <li>&quot;IMAGER_NOLOG&quot; - build Imager with logging disabled.</li> <li>&quot;IMAGER_DEBUG_MALLOC&quot; - build Imager with it's debug malloc wrappers. This is <i>not</i> compatible with threaded code.</li> <li>&quot;IM_INCPATH&quot; - equivalent to &quot;--incpath&quot;.</li> <li>&quot;IM_LIBPATH&quot; - equivalent to &quot;--libpath&quot;.</li> <li>&quot;IM_VERBOSE&quot; - equivalent to &quot;--verbose&quot;</li> <li>&quot;IM_CFLAGS&quot; - extra C compiler flags.</li> <li>&quot;IM_LFLAGS&quot; - extra linker flags.</li> <li>&quot;IM_DFLAGS&quot; - extra preprocessor flags.</li>
</ul> <h2>EXTERNAL LIBRARIES</h2>
<p>Some of the file format and font modules included with Imager use external libraries, which should be installed before you try to install Imager itself.</p>
<p>If you don't have the libraries installed then Imager itself will install successfully, but the file format or font support module won't be.</p>
<p>Preferably the latest version of each library should be used, simple because it has the latest security fixes.</p> <h3>PNG - &quot;libpng&quot;</h3>
<p>Imager::File::PNG uses &quot;libpng&quot; <br/> &lt;http://www.libpng.org/pub/png/libpng.html&gt; for PNG image file support.</p>
<p>Debian package: &quot;libpng-dev&quot;</p>
<p>Redhat package: &quot;libpng-devel&quot;</p>
<p>Cygwin: &quot;libpng-devel&quot;</p> <h3>TIFF - &quot;libtiff&quot;</h3>
<p>Imager::File::TIFF uses &quot;libtiff&quot; &lt;http://www.remotesensing.org/libtiff/&gt; for GIF image file support.</p>
<p>Version 3.6.0 or later is required to avoid an exploit with infinite IFD loops, though it's possible some distributions have applied the fix to older versions as a security fix.</p>
<p>Version 3.9.0 is rejected during the probe process due to a serious bug, fixed in 3.9.1.</p>
<p>Debian package: &quot;libtiff4-dev&quot;</p>
<p>Redhat package: &quot;libtiff-devel&quot;</p>
<p>Cygwin: &quot;libtiff-devel&quot;</p> <h3>GIF - &quot;libgif&quot;</h3>
<p>Imager::File::GIF uses &quot;libgif&quot; &lt;http://sourceforge.net/projects/giflib/&gt; for GIF image file support.</p>
<p>&quot;libgif&quot; releases 4.2.0 and 5.0.0 are specifically not supported, due to bugs in those versions.</p>
<p>Release 4.1.4 or later should be used.</p>
<p>&quot;giflib&quot; 3 is no longer supported.</p>
<p>&quot;libungif&quot; is no longer supported as an alternative.</p>
<p>Debian package: &quot;libgif-dev&quot;</p>
<p>Redhat package: &quot;giflib-devel&quot;</p>
<p>Cygwin: &quot;libgif-devel&quot;</p> <h3>JPEG - &quot;libjpeg&quot;</h3>
<p>Imager::File::JPEG uses &quot;libjpeg&quot; &lt;http://www.ijg.org/&gt; for JPEG image file support.</p>
<p>You may also use &quot;libjpeg-turbo&quot; <br/> &lt;http://sourceforge.net/projects/libjpeg-turbo/&gt; or &quot;mozjpeg&quot; <br/> &lt;https://github.com/mozilla/mozjpeg&gt; by setting the installed library's <i>pkgconfig/</i> directory in `PKG_CONFIG_PATH`, eg:</p>

<pre>  PKG_CONFIG_PATH=/home/tony/local/mozjpeg-3.0git/lib/pkgconfig/ perl Makefile.PL
  PKG_CONFIG_PATH=/home/tony/local/jpeg-turbo-2.0.4git/lib/pkgconfig/ perl Makefile.PL
</pre>
<p>To install older releases of &quot;libjpeg&quot; from source, you'll need to run:</p>

<pre>  make install-lib
</pre>
<p>to install the libraries. &quot;make install&quot; only installs the program binaries.</p>
<p>Redhat package: &quot;libjpeg-devel&quot;</p>
<p>Debian package: &quot;libjpeg-dev&quot;</p>
<p>Cygwin: &quot;libjpeg-devel&quot;</p> <h3>Freetype 2.x - &quot;libfreetype&quot;</h3>
<p>Imager::Font::FT2 uses Freetype 2 (&quot;libfreetype&quot;) &lt;http://www.freetype.org/&gt; for font support, supporting too many font formats to mention here.</p>
<p>This is the recommended library to use for font support.</p>
<p>Debian package: &quot;libfreetype6-dev&quot;</p>
<p>Redhat package: &quot;freetype-devel&quot;</p>
<p>Cygwin: &quot;libfreetype-devel&quot;</p> <h3>Win32 GDI fonts</h3>
<p>Imager::Font::W32 uses Win32 GDI &lt;http://msdn.microsoft.com/en-us/library/dd145203%28v=vs.85%29.aspx&gt; to render text using installed Windows fonts.</p>
<p>This requires Win32 SDK headers and libraries, and is only expected to work on native Win32 or Cygwin.</p>
<p>For this to work under Cygwin, install the &quot;w32api-headers&quot; and &quot;w32api-runtime&quot; packages.</p> <h3>&quot;t1lib&quot;</h3>
<p>Imager::Font::T1 uses &quot;t1lib&quot; &lt;http://www.t1lib.org/&gt; for font support, supporting Postscript Type 1 fonts only.</p>
<p>T1Lib is abandonware, the latest released version has several bugs that reliably crash on 64-bit systems.</p>
<p>Expect &quot;Imager::Font::T1&quot; to be unbundled from the Imager distribution at some point.</p>
<p>Debian package: &quot;libt1-dev&quot;</p>
<p>Redhat package: &quot;t1lib-devel&quot;</p> <h3>Freetype 1.x - &quot;libttf&quot;</h3>
<p>Imager uses Freetype 1 (&quot;libttf&quot;) &lt;http://www.freetype.org/&gt; if available for font support, supporting TTF fonts only.</p>
<p>Freetype 1.x is essentially unsupported and shouldn't be used for new code.</p>
<p>Expect Freetype 1 support to be removed from Imager at some point.</p> <h2>PLATFORM SPECIFICS</h2> <h3>Linux</h3>
<p>Several distributions include an Imager package, but they are typically several releases behind due to the nature of release cycles.</p>
<p>Imager typically supports the external libraries as packaged with any supported release of Linux.</p>
<p><i>Debian</i></p>
<p>To install the libraries used by Imager under Debian (or Ubuntu), run as root (or with sudo):</p>

<pre>  apt-get install libgif-dev libjpeg8-dev libtiff4-dev libpng12-dev libfreetype6-dev
</pre>
<p>You may also need to install development tools:</p>

<pre>  apt-get install build-essential
</pre>
<p><i>Redhat</i></p>
<p>To install the libraries used by Imager under Redhat and related Linux distributions, run as root (or sudo):</p>

<pre>  yum install giflib-devel libjpeg-devel libtiff-devel libpng-devel freetype-devel
</pre>
<p>To install the development tools needed:</p>

<pre>  yum install gcc
</pre>
<p>(which appears to be enough on a base Redhat-like install) or the more commonly recommended recipe:</p>

<pre>  yum groupinstall &quot;Development Tools&quot;
</pre>
<p>which is massive overkill.</p> <h3>Mac OS X</h3>
<p><i>Building libraries</i></p>
<p>The default perl build in Snow Leopard and Lion is a fat binary, and default builds of &quot;giflib&quot;, &quot;libpng&quot; and &quot;libjpeg&quot; (and maybe other libraries) will produce link failures.</p>
<p>To avoid this you need to supply a &quot;CFLAGS&quot; parameter to the library's configure script, but since the &quot;-arch&quot; flag conflicts with the options used to build the dependency files, you need to supply another flag to disable dependency tracking.</p>
<p>Snow Leopard fat binaries include &quot;i386&quot;, &quot;x86_64&quot; and &quot;PPC&quot; objects, hence you would run configure like:</p>

<pre>  ./configure --disable-dependency-tracking CFLAGS='-arch x86_64 -arch i386 -arch ppc'
</pre>
<p>Lion doesn't support &quot;PPC&quot;, so there you run configure like:</p>

<pre>  ./configure --disable-dependency-tracking CFLAGS='-arch x86_64 -arch i386'
</pre>
<p>For &quot;libgif&quot; you might also want to supply the &quot;--without-x&quot; option:</p>

<pre>  ./configure --disable-dependency-tracking --without-x CFLAGS='-arch x86_64 -arch i386'
</pre>
<p>If you copy library files into place manually, you may need to run &quot;ranlib&quot; on them in their new location:</p>

<pre>  ranlib /usr/local/lib/libgif.a
</pre>
<p><i>Macintosh </i><i>&quot;dfont&quot;</i><i> and suitcase font support</i></p>
<p>Through Freetype 2.1, Imager can use Macintosh &quot;DFON&quot; (&quot;.dfont&quot;) fonts and suitcase font files.</p>
<p>If you want to be able to use more than just the first face in the font file though, you will need to configure &quot;freetype2&quot; with the --with-old-mac-fonts option:</p>

<pre>  ./configure --with-old-mac-fonts
</pre>
<p>You can use the index option to get to the other font faces in the file:</p>

<pre>  # get the second face from $file
  my $font = Imager::Font-&gt;new(file=&gt;$file, index=&gt;1)
    or die Imager-&gt;errstr;
</pre>
<p>If you're using a suitcase font, you will also need to force the use of Freetype 2 with the type argument:</p>

<pre>  my $font = Imager::Font-&gt;new(file=&gt;$suitcase, type=&gt;'ft2', index=&gt;$index)
    or die Imager-&gt;errstr;
</pre> <h3>Microsoft Windows</h3>
<p>The simplest way to install the libraries used by Imager is to install Strawberry perl &lt;http://strawberryperl.com/&gt;.</p>
<p>You can then use either the bundled Imager, or install from CPAN.</p>
<p>If you get errors from your make tool, make sure you're using the same make that was used to build your perl - &quot;nmake&quot; for Visual C/C++ and &quot;dmake&quot; for MinGW, run:</p>

<pre>  perl -V:make
</pre>
<p>to see which make was used to build your perl.</p> <h3>Cygwin</h3>
<p>To build Imager with as much library support as possible on Cygwin, install the following packages:</p>

<pre>  libjpeg-devel libpng-devel libgif-devel libtiff-devel
  libfreetype-devel t1lib-devel w32api-headers w32api-runtime
</pre>
<p>If you see an error under cygwin during testing along the lines of:</p>

<pre>  C:\cygwin\bin\perl.exe: *** unable to remap C:\cygwin\...some dll to the 
    same address as parent (0x...) != 0x....
</pre>
<p>you will need to install the cygwin &quot;rebase&quot; package and run:</p>

<pre>  $ rebaseall -v
</pre>
<p>or possibly, just:</p>

<pre>  $ perlrebase
</pre>
<p>will fix the problem. 64-bit Cygwin significantly reduces occurrences of this problem.</p> <h2>Other issues</h2> <h3>Freetype 1.x vs Freetype 2.x</h3>
<p>Freetype 1.x is no longer recommended, is no longer supported upstream, and receives only limited updates in Imager.</p>
<p>These two libraries have some conflicting include file names, but as long as you don't put the Freetype 2.x <i>freetype.h</i> directory in the include path it should all work.</p>
<p>Put the directory containing <i>ft2build.h</i> in the include path, but not the directory containing the freetype 2.x <i>freetype.h</i>.</p>
<p>If you see compilation errors from font.c you've probably made the mistake of putting the Freetype 2.x <i>freetype.h</i> directory into the include path.</p>
<p>To see which directories should be in the include path, try:</p>

<pre>  freetype-config --cflags
</pre>
<p>Ideally, &quot;freetype-config&quot; should be in the PATH when building Imager with freetype 2.x support, in which case Imager::Font::FT2 can configure itself.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
