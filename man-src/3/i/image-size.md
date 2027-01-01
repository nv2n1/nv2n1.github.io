---
title: "Image::Size(3)"
name: "image-size"
section: "3"
letter: "i"
url: "/docs/linux/man/3-image-size/"
description: "Image::Size – read the dimensions of an image in several popular formats"
---

<p>Image::Size – read the dimensions of an image in several popular formats</p> <h2>SYNOPSIS</h2>
<pre><code>    use Image::Size;
    # Get the size of globe.gif
    ($globe_x, $globe_y) = imgsize("globe.gif");
    # Assume X=60 and Y=40 for remaining examples
    use Image::Size 'html_imgsize';
    # Get the size as 'width="X" height="Y"' for HTML generation
    $size = html_imgsize("globe.gif");
    # $size == 'width="60" height="40"'
    use Image::Size 'attr_imgsize';
    # Get the size as a list passable to routines in CGI.pm
    @attrs = attr_imgsize("globe.gif");
    # @attrs == ('-width', 60, '-height', 40)
    use Image::Size;
    # Get the size of an in-memory buffer
    ($buf_x, $buf_y) = imgsize(\$buf);
    # Assuming that $buf was the data, imgsize() needed a
    $ reference to a scalar</code></pre><h2>DESCRIPTION</h2>
<p>The <b>Image::Size</b> library is based upon the &quot;wwwis&quot; script written by Alex Knowles <i>(alex@ed.ac.uk)</i>, a tool to examine HTML and add 'width' and 'height' parameters to image tags. The sizes are cached internally based on file name, so multiple calls on the same file name (such as images used in bulleted lists, for example) do not result in repeated computations.</p> <h2>SUBROUTINES/METHODS</h2>
<p><b>Image::Size</b> provides three interfaces for possible import:</p>
<dl> 
<dt>imgsize(<i>stream</i>)</dt> 
<dd>Returns a three-item list of the X and Y dimensions (width and height, in that order) and image type of <i>stream</i>. Errors are noted by undefined (<b>undef</b>) values for the first two elements, and an error string in the third. The third element can be (and usually is) ignored, but is useful when sizing data whose type is unknown.</dd> 
<dt>html_imgsize(<i>stream</i>)</dt> 
<dd>Returns the width and height (X and Y) of <i>stream</i> pre-formatted as a single string 'width=&quot;X&quot; height=&quot;Y&quot;' suitable for addition into generated HTML IMG tags. If the underlying call to &quot;imgsize&quot; fails, <b>undef</b> is returned. The format returned is dually suited to both HTML and XHTML.</dd> 
<dt>attr_imgsize(<i>stream</i>)</dt> 
<dd>Returns the width and height of <i>stream</i> as part of a 4-element list useful for routines that use hash tables for the manipulation of named parameters, such as the Tk or CGI libraries. A typical return value looks like &quot;(&quot;-width&quot;, X, &quot;-height&quot;, Y)&quot;. If the underlying call to &quot;imgsize&quot; fails, <b>undef</b> is returned.</dd>
</dl>
<p>By default, only &quot;imgsize()&quot; is exported. Any one or combination of the three may be explicitly imported, or all three may be with the tag <b>:all</b>.</p> <h3>Input Types</h3>
<p>The sort of data passed as <i>stream</i> can be one of three forms:</p>
<dl> 
<dt>string</dt> 
<dd>If an ordinary scalar (string) is passed, it is assumed to be a file name (either absolute or relative to the current working directory of the process) and is searched for and opened (if found) as the source of data. Possible error messages (see DIAGNOSTICS below) may include file-access problems.</dd> 
<dt>scalar reference</dt> 
<dd>If the passed-in stream is a scalar reference, it is interpreted as pointing to an in-memory buffer containing the image data.  <pre>        # Assume that &amp;read_data gets data somewhere (WWW, etc.)
        $img = &amp;read_data;
        ($x, $y, $id) = imgsize(\$img);
        # $x and $y are dimensions, $id is the type of the image
    </pre> </dd> 
<dt>Open file handle</dt> 
<dd>The third option is to pass in an open filehandle (such as an object of the &quot;IO::File&quot; class, for example) that has already been associated with the target image file. The file pointer will necessarily move, but will be restored to its original position before subroutine end.  <pre>        # $fh was passed in, is IO::File reference:
        ($x, $y, $id) = imgsize($fh);
        # Same as calling with filename, but more abstract.
    </pre> </dd>
</dl> <h3>Recognized Formats</h3>
<p>Image::Size natively understands and sizes data in the following formats:</p>
<dl> 
<dt>GIF</dt> 
 
<dt>JPG</dt> 
 
<dt>XBM</dt> 
 
<dt>XPM</dt> 
 
<dt>PPM family (PPM/PGM/PBM)</dt> 
 
<dt>XV thumbnails</dt> 
 
<dt>PNG</dt> 
 
<dt>MNG</dt> 
 
<dt>TIF</dt> 
 
<dt>BMP</dt> 
 
<dt>PSD (Adobe PhotoShop)</dt> 
 
<dt>SWF (ShockWave/Flash)</dt> 
 
<dt>CWS (FlashMX, compressed SWF, Flash 6)</dt> 
 
<dt>PCD (Kodak PhotoCD, see notes below)</dt> 
 
<dt>EMF (Windows Enhanced Metafile Format)</dt> 
 
<dt>WEBP</dt> 
 
<dt>ICO (Microsoft icon format)</dt> 
 
<dt>CUR (Microsoft mouse cursor format)</dt> 

</dl>
<p>Additionally, if the <b>Image::Magick</b> module is present, the file types supported by it are also supported by Image::Size. See also &quot;CAVEATS&quot;.</p>
<p>When using the &quot;imgsize&quot; interface, there is a third, unused value returned if the programmer wishes to save and examine it. This value is the identity of the data type, expressed as a 2-3 letter abbreviation as listed above. This is useful when operating on open file handles or in-memory data, where the type is as unknown as the size. The two support routines ignore this third return value, so those wishing to use it must use the base &quot;imgsize&quot; routine.</p>
<p>Note that when the <b>Image::Magick</b> fallback is used (for all non-natively supported files), the data type identity comes directly from the 'format' parameter reported by <b>Image::Magick</b>, so it may not meet the 2-3 letter abbreviation format. For example, a WBMP file might be reported as 'Wireless Bitmap (level 0) image' in this case.</p> <h3>Information Caching and $NO_CACHE</h3>
<p>When a filename is passed to any of the sizing routines, the default behavior of the library is to cache the resulting information. The modification-time of the file is also recorded, to determine whether the cache should be purged and updated. This was originally added due to the fact that a number of CGI applications were using this library to generate attributes for pages that often used the same graphical element many times over.</p>
<p>However, the caching can lead to problems when the files are generated dynamically, at a rate that exceeds the resolution of the modification-time value on the filesystem. Thus, the optionally-importable control variable $NO_CACHE has been introduced. If this value is anything that evaluates to a non-false value (be that the value 1, any non-null string, etc.) then the cacheing is disabled until such time as the program re-enables it by setting the value to false.</p>
<p>The parameter $NO_CACHE may be imported as with the <b>imgsize</b> routine, and is also imported when using the import tag <b></b><b>&quot;:all&quot;</b><b></b>. If the programmer chooses not to import it, it is still accessible by the fully-qualified package name, <b></b><b>$Image::Size::NO_CACHE</b><b></b>.</p> <h3>Sharing the Cache Between Processes</h3>
<p>If you are using <b>Image::Size</b> in a multi-thread or multi-process environment, you may wish to enable sharing of the cached information between the processes (or threads). Image::Size does not natively provide any facility for this, as it would add to the list of dependencies.</p>
<p>To make it possible for users to do this themselves, the %CACHE hash-table that <b>Image::Size</b> uses internally for storage may be imported in the <b>use</b> statement. The user may then make use of packages such as <b>IPC::MMA</b> (IPC::MMA) that can &quot;tie&quot; a hash to a shared-memory segment:</p>

<pre>    use Image::Size qw(imgsize %CACHE);
    use IPC::MMA;
    ...
    tie %CACHE, 'IPC::MM::Hash', $mmHash; # $mmHash via mm_make_hash
    # Now, forked processes will share any changes made to the cache
</pre> <h3>Sizing PhotoCD Images</h3>
<p>With version 2.95, support for the Kodak PhotoCD image format is included. However, these image files are not quite like the others. One file is the source of the image in any of a range of pre-set resolutions (all with the same aspect ratio). Supporting this here is tricky, since there is nothing inherent in the file to limit it to a specific resolution.</p>
<p>The library addresses this by using a scale mapping, and requiring the user (you) to specify which scale is preferred for return. Like the $NO_CACHE setting described earlier, this is an importable scalar variable that may be used within the application that uses <b>Image::Size</b>. This parameter is called $PCD_SCALE, and is imported by the same name. It, too, is also imported when using the tag <b></b><b>&quot;:all&quot;</b><b></b> or may be referenced as <b></b><b>$Image::Size::PCD_SCALE</b><b></b>.</p>
<p>The parameter should be set to one of the following values:</p>

<pre>        base/16
        base/4
        base
        base4
        base16
        base64
</pre>
<p>Note that not all PhotoCD disks will have included the &quot;base64&quot; resolution. The actual resolutions are not listed here, as they are constant and can be found in any documentation on the PCD format. The value of $PCD_SCALE is treated in a case-insensitive manner, so &quot;base&quot; is the same as &quot;Base&quot; or &quot;BaSe&quot;. The default scale is set to &quot;base&quot;.</p>
<p>Also note that the library makes no effort to read enough of the PCD file to verify that the requested resolution is available. The point of this library is to read as little as necessary so as to operate efficiently. Thus, the only real difference to be found is in whether the orientation of the image is portrait or landscape. That is in fact all that the library extracts from the image file.</p> <h3>Controlling Behavior with GIF Images</h3>
<p>GIF images present a sort of unusual situation when it comes to reading size. Because GIFs can be a series of sub-images to be played as an animated sequence, what part does the user want to get the size for?</p>
<p>When dealing with GIF files, the user may control the behavior by setting the global value <b></b><b>$Image::Size::GIF_BEHAVIOR</b><b></b>. Like the PCD setting, this may be imported when loading the library. Three values are recognized by the GIF-handling code:</p>
<dl> 
<dt>0</dt> 
<dd>This is the default value. When this value is chosen, the returned dimensions are those of the &quot;screen&quot;. The &quot;screen&quot; is the display area that the GIF declares in the first data block of the file. No sub-images will be greater than this in size; if they are, the specification dictates that they be cropped to fit within the box. <p>This is also the fastest method for sizing the GIF, as it reads the least amount of data from the image stream.</p> </dd> 
<dt>1</dt> 
<dd>If this value is set, then the size of the first sub-image within the GIF is returned. For plain (non-animated) GIF files, this would be the same as the screen (though it doesn't have to be, strictly-speaking). <p>When the first image descriptor block is read, the code immediately returns, making this only slightly-less efficient than the previous setting.</p> </dd> 
<dt>2</dt> 
<dd>If this value is chosen, then the code loops through all the sub-images of the animated GIF, and returns the dimensions of the largest of them. <p>This option requires that the full GIF image be read, in order to ensure that the largest is found.</p> </dd>
</dl>
<p>Any value outside this range will produce an error in the GIF code before any image data is read.</p>
<p>The value of dimensions other than the view-port (&quot;screen&quot;) is dubious. However, some users have asked for that functionality.</p> <h2>Image::Size AND WEBSERVERS</h2>
<p>There are a few approaches to getting the most out of <b>Image::Size</b> in a multi-process webserver environment. The two most common are pre-caching and using shared memory. These examples are focused on Apache, but should be adaptable to other server approaches as well.</p> <h3>Pre-Caching Image Data</h3>
<p>One approach is to include code in an Apache start-up script that reads the information on all images ahead of time. A script loaded via &quot;PerlRequire&quot;, for example, becomes part of the server memory before child processes are created. When the children are created, they come into existence with a pre-primed cache already available.</p>
<p>The shortcoming of this approach is that you have to plan ahead of time for which image files you need to cache. Also, if the list is long-enough it can slow server start-up time.</p>
<p>The advantage is that it keeps the information centralized in one place and thus easier to manage and maintain. It also requires no additional CPAN modules.</p> <h3>Shared Memory Caching</h3>
<p>Another approach is to introduce a shared memory segment that the individual processes all have access to. This can be done with any of a variety of shared memory modules on CPAN.</p>
<p>Probably the easiest way to do this is to use one of the packages that allow the tying of a hash to a shared memory segment. You can use this in combination with importing the hash table variable that is used by <b>Image::Size</b> for the cache, or you can refer to it explicitly by full package name:</p>

<pre>    use IPC::Shareable;
    use Image::Size;
    tie %Image::Size::CACHE, 'IPC::Shareable', 'size', { create =&gt; 1 };
</pre>
<p>That example uses <b>IPC::Shareable</b> (see IPC::Shareable) and uses the option to the &quot;tie&quot; command that tells <b>IPC::Shareable</b> to create the segment. Once the initial server process starts to create children, they will all share the tied handle to the memory segment.</p>
<p>Another package that provides this capability is <b>IPC::MMA</b> (see IPC::MMA), which provides shared memory management via the <i>mm</i> library from Ralf Engelschall (details available in the documentation for <b>IPC::MMA</b>):</p>

<pre>    use IPC::MMA;
    use Image::Size qw(%CACHE);
    my $mm = mm_create(65536, '/tmp/test_lockfile');
    my $mmHash = mm_make_hash($mm);
    tie %CACHE, 'IPC::MM::Hash', $mmHash;
</pre>
<p>As before, this is done in the start-up phase of the webserver. As the child processes are created, they inherit the pointer to the existing shared segment.</p> <h2>MORE EXAMPLES</h2>
<p>The <b>attr_imgsize</b> interface is also well-suited to use with the Tk extension:</p>

<pre>    $image = $widget-&gt;Photo(-file =&gt; $img_path, attr_imgsize($img_path));
</pre>
<p>Since the &quot;Tk::Image&quot; classes use dashed option names as &quot;CGI&quot; does, no further translation is needed.</p>
<p>This package is also well-suited for use within an Apache web server context. File sizes are cached upon read (with a check against the modified time of the file, in case of changes), a useful feature for a <b>mod_perl</b> environment in which a child process endures beyond the lifetime of a single request. Other aspects of the <b>mod_perl</b> environment cooperate nicely with this module, such as the ability to use a sub-request to fetch the full pathname for a file within the server space. This complements the HTML generation capabilities of the <b>CGI</b> module, in which &quot;CGI::img&quot; wants a URL but &quot;attr_imgsize&quot; needs a file path:</p>

<pre>    # Assume $Q is an object of class CGI, $r is an Apache request object.
    # $imgpath is a URL for something like &quot;/img/redball.gif&quot;.
    $r-&gt;print($Q-&gt;img({ -src =&gt; $imgpath,
                        attr_imgsize($r-&gt;lookup_uri($imgpath)-&gt;filename) }));
</pre>
<p>The advantage here, besides not having to hard-code the server document root, is that Apache passes the sub-request through the usual request lifecycle, including any stages that would re-write the URL or otherwise modify it.</p> <h2>DIAGNOSTICS</h2>
<p>The base routine, &quot;imgsize&quot;, returns <b>undef</b> as the first value in its list when an error has occurred. The third element contains a descriptive error message.</p>
<p>The other two routines simply return <b>undef</b> in the case of error.</p> <h2>CAVEATS</h2>
<p>Caching of size data can only be done on inputs that are file names. Open file handles and scalar references cannot be reliably transformed into a unique key for the table of cache data. Buffers could be cached using the MD5 module, and perhaps in the future I will make that an option. I do not, however, wish to lengthen the dependency list by another item at this time.</p>
<p>As <b>Image::Magick</b> operates on file names, not handles, the use of it is restricted to cases where the input to &quot;imgsize&quot; is provided as file name.</p> <h2>SEE ALSO</h2>
<p>Image::Magick and Image::Info Perl modules at CPAN. The <b>Graphics::Magick</b> Perl API at &lt;http://www.graphicsmagick.org/perl.html&gt;.</p> <h2>CONTRIBUTORS</h2>
<p>Perl module interface by Randy J. Ray <i>(rjray@blackperl.com)</i>, original image-sizing code by Alex Knowles <i>(alex@ed.ac.uk)</i> and Andrew Tong <i>(werdna@ugcs.caltech.edu)</i>, used with their joint permission.</p>
<p>Some bug fixes submitted by Bernd Leibing <i>(bernd.leibing@rz.uni-ulm.de)</i>. PPM/PGM/PBM sizing code contributed by Carsten Dominik <i>(dominik@strw.LeidenUniv.nl)</i>. Tom Metro <i>(tmetro@vl.com)</i> re-wrote the JPG and PNG code, and also provided a PNG image for the test suite. Dan Klein <i>(dvk@lonewolf.com)</i> contributed a re-write of the GIF code. Cloyce Spradling <i>(cloyce@headgear.org)</i> contributed TIFF sizing code and test images. Aldo Calpini <i>(a.calpini@romagiubileo.it)</i> suggested support of BMP images (which I <i>really</i> should have already thought of :-) and provided code to work with. A patch to allow html_imgsize to produce valid output for XHTML, as well as some documentation fixes was provided by Charles Levert <i>(charles@comm.polymtl.ca)</i>. The ShockWave/Flash support was provided by Dmitry Dorofeev <i>(dima@yasp.com)</i>. Though I neglected to take note of who supplied the PSD (PhotoShop) code, a bug was identified by Alex Weslowski &lt;aweslowski@rpinteractive.com&gt;, who also provided a test image. PCD support was adapted from a script made available by Phil Greenspun, as guided to my attention by Matt Mueller <i>mueller@wetafx.co.nz</i>. A thorough read of the documentation and source by Philip Newton <i>Philip.Newton@datenrevision.de</i> found several typos and a small buglet. Ville Skytt� <i>(ville.skytta@iki.fi)</i> provided the MNG and the Image::Magick fallback code. Craig MacKenna <i>(mackenna@animalhead.com)</i> suggested making the cache available so that it could be used with shared memory, and helped test my change before release.</p> <h2>BUGS</h2>
<p>Please report any bugs or feature requests to &quot;bug-image-size at rt.cpan.org&quot;, or through the web interface at &lt;http://rt.cpan.org/NoAuth/ReportBug.html?Queue=Image-Size&gt;. I will be notified, and then you'll automatically be notified of progress on your bug as I make changes.</p> <h2>SUPPORT</h2>
<ul> <li>RT: CPAN's request tracker <p>&lt;http://rt.cpan.org/NoAuth/Bugs.html?Dist=Image-Size&gt;</p> </li> <li>AnnoCPAN: Annotated CPAN documentation <p>&lt;http://annocpan.org/dist/Image-Size&gt;</p> </li> <li>CPAN Ratings <p>&lt;http://cpanratings.perl.org/d/Image-Size&gt;</p> </li> <li>Search CPAN <p>&lt;http://search.cpan.org/dist/Image-Size&gt;</p> </li> <li>Project page on GitHub <p>&lt;http://github.com/rjray/image-size&gt;</p> </li>
</ul> <h2>REPOSITORY</h2>
<p>&lt;https://github.com/rjray/image-size&gt;</p> <h2>LICENSE AND COPYRIGHT</h2>
<p>This file and the code within are copyright (c) 1996-2009 by Randy J. Ray.</p>
<p>Copying and distribution are permitted under the terms of the Artistic License 2.0 (&lt;http://www.opensource.org/licenses/artistic-license-2.0.php&gt;) or the GNU LGPL 2.1 (&lt;http://www.opensource.org/licenses/lgpl-2.1.php&gt;).</p> <h2>AUTHOR</h2>
<p>Randy J. Ray &quot;&lt;rjray@blackperl.com&gt;&quot;</p>
