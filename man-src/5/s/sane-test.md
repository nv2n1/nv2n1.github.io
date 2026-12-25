---
title: "sane-test(5)"
name: "sane-test"
section: "5"
letter: "s"
url: "/docs/linux/man/5-sane-test/"
description: "sane-test – SANE backend for testing frontends"
---

<p>sane-test – SANE backend for testing frontends</p> <h2>DESCRIPTION</h2>
<p>The <b>sane-test</b> library implements a SANE (Scanner Access Now Easy) backend that allows testing the SANE installation and SANE frontends. It provides access to a (nearly) unlimited number of virtual devices. There is no support for real scanners or cameras. However, the backend simulates scanning and setting options.</p>
<p>The idea is not only to find bugs in frontends but also to show all capabilities of SANE. Therefore <b>sane-test</b> implements functions and options that are not (or seldom) found in other backends.</p>
<p>The backend is commented out in <i>/etc/sane.d/dll.conf</i>, so either the comment character must be removed or the backend must be called explicitly. E.g. <i>scanimage -d test</i> or <i>xscanimage test</i>.</p>

 <h2>SCAN MODE OPTIONS</h2>
<p>Option <b>mode</b> selects the scan mode (Gray or Color).</p>
<p>Option <b>depth</b> determines the number of bits per sample (1. 8, or 16). Keep in mind, that this value refers to the sample, not the pixel. So depth=16 results in 48 bits per pixel in color mode. The most usual combinations are mode=Gray, depth=1 for lineart, mode=Gray, depth=8 for gray and mode=Color, depth=8 for color mode. The combination of color and 1-bit mode is quite obscure (8 colors) but allowed in the SANE standard. However, the meaning of bits is not defined. Currently 1 = high intensity and 0 = low intensity is used.</p>
<p>Setting option <b>hand-scanner</b> results in the test-backend behaving like a hand-scanner. Hand-scanners do not know the image height a priori. Instead, they return a height of -1. Setting this option allows one to test whether a frontend can handle this correctly. This option also enables a fixed width of 11 cm.</p>
<p>Setting option <b>three-pass</b> simulates a three-pass scanner. Older color scanners needed to scan the image once per color (red/green/blue) to get the full image. Therefore, in this mode three single frames are transmitted in color mode.</p>
<p>Option <b>three-pass-order</b> provides support for changing the order of the three frames (see option three-pass above). A frontend should support all orders.</p>
<p>Option <b>resolution</b> sets the resolution of the image in dots per inch.</p>
<p>Option <b>source</b> can be used to simulate an Automatic Document Feeder (ADF). After 10 scans, the ADF will be &quot;empty&quot;.</p> <h2>SPECIAL OPTIONS</h2>
<p>Option <b>test-picture</b> allows one to set the image that's returned to the frontend. While &quot;Solid white&quot; and &quot;Solid black&quot; are quite obvious, the other options need some more explanation. Color patterns are used to determine if all modes and their colors are represented correctly by the frontend. The grid should look like the same in every mode and resolution. A table of all the test pictures can be found at: <i>http://www.meier-geinitz.de/sane/test-backend/test-pictures.html</i>.</p>
<p>If option <b>invert-endianness</b> is set, the upper and lower bytes of image data in 16 bit modes are exchanged. This option can be used to test the 16 bit modes of frontends, e.g. if the frontend uses the correct endianness.</p>
<p>If option <b>read-limit</b> is set, the maximum amount of data transferred with each call to <b>sane_read</b>() is limited.</p>
<p>Option <b>read-limit-size</b> sets the limit for option read-limit. A low limit slows down scanning. It can be used to detect errors in frontend that occur because of wrong assumptions on the size of the buffer or timing problems.</p>
<p>Option <b>read-delay</b> enables delaying data to the frontend.</p>
<p>Option <b>read-delay-duration</b> selects the number of microseconds the backends waits after each transfer of a buffer. This option is useful to find timing-related bugs, especially if used over the network.</p>
<p>If option <b>read-return-value</b> is different from &quot;Default&quot;, the selected status will be returned by every call to <b>sane_read</b>(). This is useful to test the frontend's handling of the SANE statuses.</p>
<p>If option <b>ppl-loss</b> is different from 0, it determines the number of pixels that are &quot;lost&quot; at the end of each line. That means, lines are padded with unused data.</p>
<p>Option <b>fuzzy-parameters</b> selects that fuzzy (inexact) parameters are returned as long as the scan hasn't been started. This option can be used to test if the frontend uses the parameters it got before the start of the scan (which it shouldn't).</p>
<p>Option <b>non-blocking</b> determines if non-blocking IO for <b>sane_read</b>() should be used if supported by the frontend.</p>
<p>If option <b>select-fd</b> is set, the backend offers a select filedescriptor for detecting if <b>sane_read()</b> will return data.</p>
<p>If option <b>enable-test-options</b> is set, a fairly big list of options for testing the various SANE option types is enabled.</p>
<p>Option <b>print-options</b> can be used to print a list of all options to standard error.</p> <h2>GEOMETRY OPTIONS</h2>
<p>Option <b>tl-x</b> determines the top-left x position of the scan area.</p>
<p>Option <b>tl-y</b> determines the top-left y position of the scan area.</p>
<p>Option <b>br-x</b> determines the bottom-right x position of the scan area.</p>
<p>Option <b>br-y</b> determines the bottom-right y position of the scan area.</p> <h2>BOOL TEST OPTIONS</h2>
<p>There are 6 bool test options in total. Each option is numbered. (3/6) means: this is option 3 of 6. The numbering scheme is intended for easier detection of options not displayed by the frontend (because of missing support or bugs).</p>
<p>Option <b>bool-soft-select-soft-detect</b> (1/6) is a bool test option that has soft select and soft detect (and advanced) capabilities. That's just a normal bool option.</p>
<p>Option <b>bool-hard-select-soft-detect</b> (2/6) is a bool test option that has hard select and soft detect (and advanced) capabilities. That means the option can't be set by the frontend but by the user (e.g. by pressing a button at the device).</p>
<p>Option <b>bool-hard-select</b> (3/6) is a bool test option that has hard select (and advanced) capabilities. That means the option can't be set by the frontend but by the user (e.g. by pressing a button at the device) and can't be read by the frontend.</p>
<p>Option <b>bool-soft-detect</b> (4/6) is a bool test option that has soft detect (and advanced) capabilities. That means the option is read-only.</p>
<p>Option <b>bool-soft-select-soft-detect-emulated</b> (5/6) is a Bool test option that has soft select, soft detect, and emulated (and advanced) capabilities.</p>
<p>Option <b>bool-soft-select-soft-detect-auto</b> (6/6) is a Bool test option that has soft select, soft detect, and automatic (and advanced) capabilities. This option can be automatically set by the backend.</p> <h2>INT TEST OPTIONS</h2>
<p>There are 7 int test options in total.</p>
<p>Option <b>int</b> (1/7) is an int test option with no unit and no constraint set.</p>
<p>Option <b>int-constraint-range</b> (2/7) is an int test option with unit pixel and constraint range set. Minimum is 4, maximum 192, and quant is 2.</p>
<p>Option <b>int-constraint-word-list</b> (3/7) is an int test option with unit bits and constraint word list set.</p>
<p>Option <b>int-constraint-array</b> (4/7) is an int test option with unit mm and using an array without constraints.</p>
<p>Option <b>int-constraint-array-constraint-range</b> (5/7) is an int test option with unit mm and using an array with a range constraint. Minimum is 4, maximum 192, and quant is 2.</p>
<p>Option <b>int-constraint-array-constraint-word-list</b> (6/7) is an int test option with unit percent and using an array or word list constraint.</p>
<p>Option <b>int-inexact</b> (7/7) is an int test option that increments the requested value and returns flag SANE_INFO_INEXACT.</p>

 <h2>FIXED TEST OPTIONS</h2>
<p>There are 3 fixed test options in total.</p>
<p>Option <b>fixed</b> (1/3) is a fixed test option with no unit and no constraint set.</p>
<p>Option <b>fixed-constraint-range</b> (2/3) is a fixed test option with unit microsecond and constraint range set. Minimum is -42.17, maximum 32767.9999, and quant is 2.0.</p>
<p>Option <b>fixed-constraint-word-list</b> (3/3) is a fixed test option with no unit and constraint word list set.</p> <h2>STRING TEST OPTIONS</h2>
<p>There are 3 string test options in total.</p>
<p>Option <b>string</b> (1/3) is a string test option without constraint.</p>
<p>Option <b>string-constraint-string-list</b> (2/3) is a string test option with string list constraint.</p>
<p>Option <b>string-constraint-long-string-list</b> (3/3) is a string test option with string list constraint. Contains some more entries...</p> <h2>BUTTON TEST OPTION</h2>
<p>Option <b>button</b> (1/1) is a Button test option. Prints some text...</p> <h2>FILES</h2>
<dl> 
<dt><i>/etc/sane.d/test.conf</i></dt> 
<dd>The backend configuration file (see also description of <b>SANE_CONFIG_DIR</b> below). The initial values of most of the basic SANE options can be configured in this file. A template containing all the default values is provided together with this backend. One of the more interesting values may be <b>number_of_devices</b>. It can be used to check the frontend's ability to show a long list of devices. The config values concerning resolution and geometry can be useful to test the handling of big file sizes.  </dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-test.a</i></dt> 
<dd>The static library implementing this backend.</dd> 
<dt><i>/usr/lib/x86_64-linux-gnu/sane/libsane-test.so</i></dt> 
<dd>The shared library implementing this backend (present on systems that support dynamic loading).  </dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>SANE_CONFIG_DIR</b></dt> 
<dd>This environment variable specifies the list of directories that may contain the configuration file. On *NIX systems, the directories are separated by a colon (`:'), under OS/2, they are separated by a semi-colon (`;'). If this variable is not set, the configuration file is searched in two default directories: first, the current working directory (&quot;.&quot;) and then in <i>/etc/sane.d</i>. If the value of the environment variable ends with the directory separator character, then the default directories are searched after the explicitly specified directories. For example, setting <b>SANE_CONFIG_DIR</b> to &quot;/tmp/config:&quot; would result in directories <i>tmp/config</i>, <i>.</i>, and <i>/etc/sane.d</i> being searched (in this order).</dd> 
<dt><b>SANE_DEBUG_TEST</b></dt> 
<dd>If the library was compiled with debug support enabled, this environment variable controls the debug level for this backend. Higher debug levels increase the verbosity of the output. <p>Example: export SANE_DEBUG_TEST=4</p>  </dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-sane/">sane</a></b>(7), <b><a href="/docs/linux/man/1-scanimage/">scanimage</a></b>(1), <b>xscanimage</b>(1) <br/> <i>http://www.meier-geinitz.de/sane/test-backend/</i></p>

 <h2>AUTHOR</h2>
<p>Henning Meier-Geinitz &lt;<i>henning@meier-geinitz.de</i>&gt;</p>
 <h2>BUGS</h2>
<p>- config file values aren't tested for correctness</p>
