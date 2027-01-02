---
title: "GD::SecurityImage(3)"
name: "gd-securityimage"
section: "3"
letter: "g"
url: "/docs/linux/man/3-gd-securityimage/"
description: "GD::SecurityImage – Security image (captcha) generator."
---

<p>GD::SecurityImage – Security image (captcha) generator.</p> <h2>VERSION</h2>
<p>version 1.75</p> <h2>SYNOPSIS</h2>
<pre><code>   use GD::SecurityImage;
   # Create a normal image
   my $image = GD::SecurityImage-&gt;new(
                  width   =&gt; 80,
                  height  =&gt; 30,
                  lines   =&gt; 10,
                  gd_font =&gt; 'giant',
               );
      $image-&gt;random( $your_random_str );
      $image-&gt;create( normal =&gt; 'rect' );
   my($image_data, $mime_type, $random_number) = $image-&gt;out;</code></pre><p>or</p><pre><code>   # use external ttf font
   my $image = GD::SecurityImage-&gt;new(
                  width    =&gt; 100,
                  height   =&gt; 40,
                  lines    =&gt; 10,
                  font     =&gt; "/absolute/path/to/your.ttf",
                  scramble =&gt; 1,
               );
      $image-&gt;random( $your_random_str );
      $image-&gt;create( ttf =&gt; 'default' );
      $image-&gt;particle;
   my($image_data, $mime_type, $random_number) = $image-&gt;out;
or you can just say (most of the public methods can be chained)
   my($image, $type, $rnd) = GD::SecurityImage-&gt;new-&gt;random-&gt;create-&gt;particle-&gt;out;</code></pre><p>to create a security image with the default settings. But that may not be useful. If you "require" the module, you must import it:</p><pre><code>   require GD::SecurityImage;
   GD::SecurityImage-&gt;import;</code></pre><p>The module also supports "Image::Magick", but the default interface uses the "GD" module. To enable "Image::Magick" support, you must call the module with the "use_magick" option:</p><pre><code>   use GD::SecurityImage use_magick =&gt; 1;</code></pre><p>If you "require" the module, you must import it:</p><pre><code>   require GD::SecurityImage;
   GD::SecurityImage-&gt;import(use_magick =&gt; 1);</code></pre><p>The module does not export anything actually. But "import" loads the necessary sub modules. If you don' t "import", the required modules will not be loaded and probably, you'll die().</p><h2>DESCRIPTION</h2>
<p>The (so called) <i>&quot;Security Images&quot;</i> are so popular. Most internet software use these in their registration screens to block robot programs (which may register tons of fake member accounts). Security images are basicaly, graphical <b>CAPTCHA</b>s (<b>C</b>ompletely <b>A</b>utomated <b>P</b>ublic <b>T</b>uring Test to Tell <b>C</b>omputers and <b>H</b>umans <b>A</b>part). This module gives you a basic interface to create such an image. The final output is the actual graphic data, the mime type of the graphic and the created random string. The module also has some <i>&quot;styles&quot;</i> that are used to create the background (or foreground) of the image.</p>
<p>If you are an &quot;Authen::Captcha&quot; user, see GD::SecurityImage::AC for migration from &quot;Authen::Captcha&quot; to &quot;GD::SecurityImage&quot;.</p>
<p>This module is <b>just an image generator</b>. Not a <i>captcha handler</i>. The validation of the generated graphic is left to your programming taste. But there are some <i>captcha handlers</i> for several Perl FrameWorks. If you are an user of one of these frameworks, see &quot;GD::SecurityImage Implementations&quot; in &quot;SEE ALSO&quot; section for information.</p> <h2>NAME</h2>
<p>GD::SecurityImage - Security image (captcha) generator.</p> <h2>COLOR PARAMETERS</h2>
<p>This module can use both RGB and HEX values as the color parameters. HEX values are recommended, since they are widely used and recognised.</p>

<pre>   $color  = '#80C0F0';     # HEX
   $color2 = [15, 100, 75]; # RGB
   $i-&gt;create($meth, $style, $color, $color2)
   $i-&gt;create(ttf =&gt; 'box', '#80C0F0', '#0F644B')
</pre>
<p>RGB values must be passed as an array reference including the three <b><i>R</i></b><i>ed</i>, <i></i><b><i>G</i></b><i>reen</i> and <i></i><b><i>B</i></b><i>lue</i> values.</p>
<p>Color conversion is transparent to the user. You can use hex values under both &quot;GD&quot; and &quot;Image::Magick&quot;. They' ll be automagically converted to RGB if you are under &quot;GD&quot;.</p> <h2>METHODS</h2> <h3>new</h3>
<p>The constructor. new() method takes several arguments. These arguments are listed below.</p>
<dl> 
<dt>width</dt> 
<dd>The width of the image (in pixels).</dd> 
<dt>height</dt> 
<dd>The height of the image (in pixels).</dd> 
<dt>ptsize</dt> 
<dd>Numerical value. The point size of the ttf character. Only necessarry if you want to use a ttf font in the image.</dd> 
<dt>lines</dt> 
<dd>The number of lines that you' ll see in the background of the image. The alignment of lines can be vertical, horizontal or angled or all of them. If you increase this parameter' s value, the image will be more cryptic.</dd> 
<dt>font</dt> 
<dd>The absolute path to your TrueType (.ttf) font file. Be aware that relative font paths are not recognized due to problems in the &quot;libgd&quot; library. <p>If you are sure that you've set this parameter to a correct value and you get warnings or you get an empty image, be sure that your path does not include spaces in it. It looks like libgd also have problems with this kind of paths (eg: '/Documents and Settings/user' under Windows).</p> <p>Set this parameter if you want to use ttf in your image.</p> </dd> 
<dt>gd_font</dt> 
<dd>If you want to use the default interface, set this parameter. The recognized values are &quot;Small&quot;, &quot;Large&quot;, &quot;MediumBold&quot;, &quot;Tiny&quot;, &quot;Giant&quot;. The names are case-insensitive; you can pass lower-cased parameters.</dd> 
<dt>bgcolor</dt> 
<dd>The background color of the image.</dd> 
<dt>send_ctobg</dt> 
<dd>If has a true value, the random security code will be displayed in the background and the lines will pass over it. (send_ctobg = send code to background)</dd> 
<dt>frame</dt> 
<dd>If has a true value, a frame will be added around the image. This option is enabled by default.</dd> 
<dt>scramble</dt> 
<dd>If set, the characters will be scrambled. If you enable this option, be sure to use a wider image, since the characters will be separated with three spaces.</dd> 
<dt>angle</dt> 
<dd>Sets the angle for scrambled/normal characters. Beware that, if you pass an &quot;angle&quot; parameter, the characters in your random string will have a fixed angle. If you do not set an &quot;angle&quot; parameter, the angle(s) will be random. <p>When the scramble option is not enabled, this parameter still controls the angle of the text. But, since the text will be centered inside the image, using this parameter without scramble option will require a taller image. Clipping will occur with smaller height values.</p> <p>Unlike the GD interface, &quot;angle&quot; is in &quot;degree&quot;s and can take values between 0 and 360.</p> </dd> 
<dt>thickness</dt> 
<dd>Sets the line drawing width. Can take numerical values. Default values are 1 for GD and 0.6 for Image:Magick.</dd> 
<dt>rndmax</dt> 
<dd>The minimum length of the random string. Default value is 6.</dd> 
<dt>rnd_data</dt> 
<dd>Default character set used to create the random string is 0..9. But, if you want to use letters also, you can set this parameter. This parameter takes an array reference as the value. <p><b>Not necessary and will not be used if you pass your own random</b> <b>string.</b></p> </dd>
</dl> <h3>random</h3>
<p>Creates the random security string or <b>sets the random string</b> to the value you have passed. If you pass your own random string, be aware that it must be at least six (defined in &quot;rndmax&quot;) characters long.</p> <h3>random_str</h3>
<p>Returns the random string. Must be called after random().</p> <h3>create</h3>
<p>This method creates the actual image. It takes four arguments, but none are mandatory.</p>

<pre>   $image-&gt;create($method, $style, $text_color, $line_color);
</pre>
<p>$method can be <b>&quot;normal&quot;</b><b></b> or <b></b><b>&quot;ttf&quot;</b><b></b>.</p>
<p>$style can be one of the following:</p>
<dl> 
<dt><b>default</b></dt> 
<dd>The default style. Draws horizontal, vertical and angular lines.</dd> 
<dt><b>rect</b></dt> 
<dd>Draws horizontal and vertical lines</dd> 
<dt><b>box</b></dt> 
<dd>Draws two filled rectangles. <p>The &quot;lines&quot; option passed to new, controls the size of the inner rectangle for this style. If you increase the &quot;lines&quot;, you'll get a smaller internal rectangle. Using smaller values like 5 can be better.</p> </dd> 
<dt><b>circle</b></dt> 
<dd>Draws circles.</dd> 
<dt><b>ellipse</b></dt> 
<dd>Draws ellipses.</dd> 
<dt><b>ec</b></dt> 
<dd>This is the combination of ellipse and circle styles. Draws both ellipses and circles.</dd> 
<dt><b>blank</b></dt> 
<dd>Draws nothing. See &quot;OTHER USES&quot;.</dd>
</dl>
<p>You can use this code to get all available style names:</p>

<pre>   my @styles = grep {s/^style_//} keys %GD::SecurityImage::Styles::;
</pre>
<p>The last two arguments ($text_color and $line_color) are the colors used in the image (text and line color -- respectively):</p>

<pre>   $image-&gt;create($method, $style, [0,0,0], [200,200,200]);
   $image-&gt;create($method, $style, '#000000', '#c8c8c8');
</pre> <h3>particle</h3>
<p>Must be called after create.</p>
<p>Adds random dots to the image. They'll cover all over the surface. Accepts two parameters; the density (number) of the particles and the maximum number of dots around the main dot.</p>

<pre>   $image-&gt;particle($density, $maxdots);
</pre>
<p>Default value of $density is dependent on your image' s width or height value. The greater value of width and height is taken and multiplied by twenty. So; if your width is 200 and height is 70, $density is &quot;200 * 20 = 4000&quot; (unless you pass your own value). The default value of $density can be too much for smaller images.</p>
<p>$maxdots defines the maximum number of dots near the default dot. Default value is 1. If you set it to 4, The selected pixel and 3 other pixels near it will be used and colored.</p>
<p>The color of the particles are the same as the color of your text (defined in create).</p> <h3>info_text</h3>
<p>This method must be called after create. If you call it early, you'll die. &quot;info_text&quot; adds an extra text to the generated image. You can also put a strip under the text. The purpose of this method is to display additional information on the image. Copyright information can be an example for that.</p>

<pre>   $image-&gt;info_text(
      x      =&gt; 'right',
      y      =&gt; 'up',
      gd     =&gt; 1,
      strip  =&gt; 1,
      color  =&gt; '#000000',
      scolor =&gt; '#FFFFFF',
      text   =&gt; 'Generated by GD::SecurityImage',
   );
</pre>
<p>Options:</p>
<dl> 
<dt>x</dt> 
<dd>Controls the horizontal location of the information text. Can be either &quot;left&quot; or &quot;right&quot;.</dd> 
<dt>y</dt> 
<dd>Controls the vertical location of the information text. Can be either &quot;up&quot; or &quot;down&quot;.</dd> 
<dt>strip</dt> 
<dd>If has a true value, a strip will be added to the background of the information text.</dd> 
<dt>gd</dt> 
<dd>This option can only be used under &quot;GD&quot;. Has no effect under Image::Magick. If has a true value, the standard GD font &quot;Tiny&quot; will be used for the information text. <p>If this option is not present or has a false value, the TTF font parameter passed to &quot;new&quot; will be used instead.</p> </dd> 
<dt>ptsize</dt> 
<dd>The ptsize value of the information text to be used with the TTF font. TTF font parameter can not be set with info_text(). The value passed to new() will be used instead.</dd> 
<dt>color</dt> 
<dd>The color of the information text.</dd> 
<dt>scolor</dt> 
<dd>The color of the strip.</dd> 
<dt>text</dt> 
<dd>This parameter controls the displayed text. If you want to display long texts, be sure to adjust the image, or clipping will occur.</dd>
</dl> <h3>out</h3>
<p>This method finally returns the created image, the mime type of the image and the random number(s) generated.</p>
<p>The returned mime type is &quot;png&quot; or &quot;gif&quot; or &quot;jpeg&quot; for &quot;GD&quot; and &quot;gif&quot; for &quot;Image::Magick&quot; (if you do not &quot;force&quot; some other format).</p>
<p>&quot;out&quot; method accepts arguments:</p>

<pre>   @data = $image-&gt;out(%args);
</pre>
<dl> 
<dt>force</dt> 
<dd>You can set the output format with the &quot;force&quot; parameter:  <pre>   @data = $image-&gt;out(force =&gt; 'png');
    </pre> <p>If &quot;png&quot; is supported by the interface (via &quot;GD&quot; or &quot;Image::Magick&quot;); you'll get a png image, if the interface does not support this format, out() method will use it's default configuration.</p> </dd> 
<dt>compress</dt> 
<dd>And with the &quot;compress&quot; parameter, you can define the compression for &quot;png&quot; and quality for &quot;jpeg&quot;:  <pre>   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 1);
   @data = $image-&gt;out(force =&gt; 'jpeg', compress =&gt; 100);
    </pre> <p>When you use &quot;compress&quot; with &quot;png&quot; format, the value of &quot;compress&quot; is ignored and it is only checked if it has a true value. With &quot;png&quot; the compression will always be 9 (maximum compression). eg:</p>  <pre>   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 1);
   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 3);
   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 5);
   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 1500);
    </pre> <p>All will default to 9. But this will disable compression:</p>  <pre>   @data = $image-&gt;out(force =&gt; 'png' , compress =&gt; 0);
    </pre> <p>But the behaviour changes if the format is &quot;jpeg&quot;; the value of &quot;compress&quot; will be used for &quot;jpeg&quot; quality; which is in the range 1..100.</p> <p>Compression and quality operations are disabled by default.</p> </dd>
</dl> <h3>raw</h3>
<p>Depending on your usage of the module; returns the raw &quot;GD::Image&quot; object:</p>

<pre>   my $gd = $image-&gt;raw;
   print $gd-&gt;png;
</pre>
<p>or the raw &quot;Image::Magick&quot; object:</p>

<pre>   my $magick = $image-&gt;raw;
   $magick-&gt;Write(&quot;gif:-&quot;);
</pre>
<p>Can be useful, if you want to modify the graphic yourself. If you want to get an <i>image type</i> see the &quot;force&quot; option in &quot;out&quot;.</p> <h3>gdbox_empty</h3>
<p>See &quot;path bug&quot; in &quot;GD bug&quot; for usage and other information on this method.</p> <h3>add_strip</h3> <h3>cconvert</h3> <h3>gdf</h3> <h3>h2r</h3> <h3>is_hex</h3> <h3>r2h</h3> <h3>random_angle</h3> <h2>UTILITY METHODS</h2> <h3>backends</h3>
<p>Returns a list of available GD::SecurityImage back-ends.</p>

<pre>   my @be = GD::SecurityImage-&gt;backends;
</pre>
<p>or</p>

<pre>   my @be = $image-&gt;backends;
</pre>
<p>If called in a void context, prints a verbose list of available GD::SecurityImage back-ends:</p>

<pre>   Available back-ends in GD::SecurityImage v1.55 are:
           GD
           Magick
   
   Search directories:
              /some/@INC/dir/containing/GDSI
</pre>
<p>you can see the output with this command:</p>

<pre>   perl -MGD::SecurityImage -e 'GD::SecurityImage-&gt;backends'
</pre>
<p>or under windows:</p>

<pre>   perl -MGD::SecurityImage -e &quot;GD::SecurityImage-&gt;backends&quot;
</pre> <h2>EXAMPLES</h2>
<p>See the tests in the distribution. Also see the demo program &quot;eg/demo.pl&quot; for an &quot;Apache::Session&quot; implementation of &quot;GD::SecurityImage&quot;.</p>
<p>Download the distribution from a CPAN mirror near you, if you don't have the files.</p>
<p>Running the test suite will also create some sample images.</p> <h3>OTHER USE CASES</h3>
<p>&quot;GD::SecurityImage&quot; drawing capabilities can also be used for <i>counter image</i> generation or displaying arbitrary messages:</p>

<pre>   use CGI qw(header);
   use GD::SecurityImage 1.64; # we need the &quot;blank&quot; style
   
   my $font  = &quot;StayPuft.ttf&quot;;
   my $rnd   = &quot;10.257&quot;; # counter data
   
   my $image = GD::SecurityImage-&gt;new(
      width  =&gt;   140,
      height =&gt;    75,
      ptsize =&gt;    30,
      rndmax =&gt;     1, # keeping this low helps to display short strings
      frame  =&gt;     0, # disable borders
      font   =&gt; $font,
   );
   
   $image-&gt;random( $rnd );
   # use the blank style, so that nothing will be drawn
   # to distort the image.
   $image-&gt;create( ttf =&gt; 'blank', '#CC8A00' );
   $image-&gt;info_text(
      text   =&gt; 'You are visitor number',
      ptsize =&gt; 10,
      strip  =&gt;  0,
      color  =&gt; '#0094CC',
   );
   $image-&gt;info_text(
      text   =&gt; '( c ) 2 0 0 7   m y s i t e',
      ptsize =&gt; 10,
      strip  =&gt;  0,
      color  =&gt; '#d7d7d7',
      y      =&gt; 'down',
   );
   
   my($data, $mime, $random) = $image-&gt;out;
   
   binmode STDOUT;
   print header -type =&gt; &quot;image/$mime&quot;;
   print $data;
</pre> <h2>ERROR HANDLING</h2>
<p>&quot;die&quot; is called in some methods if something fails. You may need to &quot;eval&quot; your code to catch exceptions.</p> <h2>TIPS</h2>
<p>If you look at the demo program (not just look at it, try to run it) you'll see that the random code changes after every request (successful or not). If you do not change the random code after a failed request and display the random code inside HTML (like <i>&quot;Wrong! It must be &lt;random&gt;&quot;</i>), then you are doing a logical mistake, since the user (or robot) can now copy &amp; paste the random code into your validator without looking at the security image and will pass the test. Just don't do that. Random code must change after every validation.</p>
<p>If you want to be a little more strict, you can also add a timeout key to the session (this feature currently does not exits in the demo) and expire the related random code after the timeout. Since robots can call the image generator directly (without requiring the HTML form), they can examine the image for a while without changing it. A timeout implemetation may prevent this.</p> <h2>BUGS</h2>
<p>See the &quot;SUPPORT&quot; section if you have a bug or request to report.</p> <h3>GD bug</h3>
<p><i>path bug</i></p>
<p>libgd and GD.pm don't like relative paths and paths that have spaces in them. If you pass a font path that is not an <b>exact path</b> or a path that have a space in it, you may get an empty image.</p>
<p>To check if the module failed to find the ttf font (when using &quot;GD&quot;), a new method added: gdbox_empty(). It must be called after create():</p>

<pre>   $image-&gt;create;
   die &quot;Error loading ttf font for GD: $@&quot; if $image-&gt;gdbox_empty;
</pre>
<p>gdbox_empty() always returns false, if you are using &quot;Image::Magick&quot;.</p> <h2>COMMON ERRORS</h2> <h3>Wrong GD installation</h3>
<p>I got some error reports saying that GD::SecurityImage dies with this error:</p>

<pre>   Can't locate object method &quot;new&quot; via package &quot;GD::Image&quot; 
   (perhaps you forgot to load &quot;GD::Image&quot;?) at ...
</pre>
<p>This is due to a <i>wrong</i> installation of the GD module. GD includes &quot;XS&quot; code and it needs to be compiled. You can't just copy/paste the <i>GD.pm</i> and expect it to work. It will not. If you are under Windows and don't have a C compiler, you have to add new repositories to install <i>GD</i>, since ActiveState' s own repositories don't include <i>GD</i>. Randy Kobes and J-L Morel have ppm repositories for both 5.6.x and 5.8.x and they both have <i>GD</i>:</p>

<pre>   http://www.bribes.org/perl/ppmdir.html
   http://theoryx5.uwinnipeg.ca/
</pre>
<p><i>bribes.org</i> also has a <i>GD::SecurityImage</i> ppd, so you can just install <i>GD::SecurityImage</i> from that repository.</p> <h3>libgd errors</h3>
<p>There are some issues related to wrong/incomplete compiling of libgd and old/new version conflicts.</p>
<p><i>libgd without TTF support</i></p>
<p>If your libgd is compiled without TTF support, you'll get an <i>empty</i> image. The lines will be drawn, but there will be no text. You can check it with &quot;gdbox_empty&quot; method.</p>
<p><i>GIF - Old libgd or libgd without GIF support enabled</i></p>
<p>If your GD has a &quot;gif&quot; method, but you get empty images with gif() method, you have to update your libgd or compile it with GIF enabled.</p>
<p>You can test if &quot;gif&quot; is working from the command line:</p>

<pre>   perl -MGD -e '$_=GD::Image-&gt;new;$_-&gt;colorAllocate(0,0,0);print$_-&gt;gif'
</pre>
<p>or under windows:</p>

<pre>   perl -MGD -e &quot;$_=GD::Image-&gt;new;$_-&gt;colorAllocate(0,0,0);print$_-&gt;gif&quot;
</pre>
<p>Conclusions:</p>
<ul> <li>If it dies, your GD is very old.</li> <li>If it prints nothing, your libgd was compiled without GIF enabled (upgrade or re-compile).</li> <li>If it prints out a junk that starts with 'GIF87a', everything is OK.</li>
</ul> <h2>CAVEAT EMPTOR</h2>
<ul> <li>Using the default library &quot;GD&quot; is a better choice. Since it is faster and does not use that much memory, while &quot;Image::Magick&quot; is slower and uses more memory.</li> <li>The internal random code generator is used <b>only</b> for demonstration purposes for this module. It may not be <i>effective</i>. You must supply your own random code and use this module to display it.</li>
</ul> <h2>SEE ALSO</h2> <h3>Other CAPTCHA Implementations &amp; Perl Modules</h3>
<ul> <li>GD, Image::Magick</li> <li>ImagePwd, Authen::Captcha.</li> <li>&quot;ImageCode&quot; Perl Module (commercial): &lt;http://www.progland.com/ImageCode.html&gt;.</li> <li>The CAPTCHA project: &lt;http://www.captcha.net/&gt;.</li> <li>A definition of CAPTCHA (From Wikipedia, the free encyclopedia): &lt;http://en.wikipedia.org/wiki/Captcha&gt;.</li> <li>WebService::CaptchasDotNet: A Perl interface to <i>http://captchas.net</i> free captcha service. <i>captchas.net</i> also offers <i>audio</i> captchas.</li>
</ul> <h3>GD::SecurityImage Implementations</h3>
<ul> <li>GD::SecurityImage::AC: &quot;Authen::Captcha&quot; drop-in replacement module.</li> <li>Sledge::Plugin::Captcha</li> <li>Catalyst::Plugin::Captcha</li> <li>CGI::Application::Plugin::CAPTCHA</li> <li>Angerwhale::Controller::Captcha</li>
</ul> <h2>AUTHOR</h2>
<p>Burak Gursoy &lt;burak@cpan.org&gt;</p> <h2>COPYRIGHT AND LICENSE</h2>
<p>This software is copyright (c) 2004 by Burak Gursoy.</p>
<p>This is free software; you can redistribute it and/or modify it under the same terms as the Perl 5 programming language system itself.</p>
