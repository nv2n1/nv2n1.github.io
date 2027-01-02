---
title: "owcapi(3)"
name: "owcapi"
section: "3"
letter: "o"
url: "/docs/linux/man/3-owcapi/"
description: "owcapi – easy C-language 1-wire interface"
---

<p><b>owcapi</b> - easy C-language 1-wire interface</p> <h2>SYNOPSIS</h2>
<p>libowcapi library to link with your program</p><h3>Initialization</h3><pre><code>ssize_t OW_init( device name or full parameter string )
ssize_t OW_init_args( int argc, char ** args )
The full set of initialization options is extensive. They correspond roughly to the command line options of owfs (1) owhttpd (1) and owftpd (1)</code></pre><h3>Get data</h3><pre><code>int OW_present( const char * path )
int OW_get( const char * path, char ** buffer, size_t * buffer_length )
ssize_t OW_lread( const char * path, unsigned char * buffer, const size_t size, const off_t offset )</code></pre><h3>Set data</h3><pre><code>ssize_t OW_put( const char * path, const char * buffer, size_t * buffer_length )
ssize_t OW_lwrite( const char * path, const unsigned char * buffer, const size_t size, const off_t offset )</code></pre><h3>Debug</h3><pre><code>void OW_set_error_level( const char *param )
void OW_set_error_print( const char *param )</code></pre><h3>Close</h3><pre><code>void OW_finish( void )</code></pre><h2>FUNCTIONS</h2> <h3>OW_init</h3>
<p><i>OW_init_string</i> offers the full flexibility of the <b>owfs (1)</b> and <b>owhttpd (1)</b> command line.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd>Can be as simple as jus the device name, a full parameter specification. One or more device names (includes tcp, serial, usb...) and command line switches. See <b>owfs (1)</b> for full syntax.</dd> 
<dt><i>Returns</i></dt> 
<dd>0 for success. -1 on error and <i>errno</i> will be set. <i>OW_finish</i> does not need to be called if <i>OW_init</i> fails.</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_init_args</h3>
<p><i>OW_init_args</i> offers the full flexibility of the <b>owfs (1)</b> and <b>owhttpd (1)</b> command line.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd>One or more device names (includes tcp, serial, usb...) and command line switches. See <b>owfs (1)</b> for full syntax. Unlike <i>OW_init_string</i> the arguments are in argv/argc format.</dd> 
<dt><i>Returns</i></dt> 
<dd>0 for success. -1 on error and <i>errno</i> will be set. <i>OW_finish</i> does not need to be called if <i>OW_init</i> fails.</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_present</h3>
<p><i>OW_present</i> is used to check presence of a 1-wire device.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>path</i> is the path to the directory or file (property).</dd> 
<dt><i>Returns</i></dt> 
<dd>0 on success. -1 on error (and <i>errno</i> is set).</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_get</h3>
<p><i>OW_get</i> is used to get directory listings and file contents. The results are put in a dynamically allocated buffer.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>path</i> is the path to the directory or file (property). <i>*buffer</i> returns a pointer to a buffer containing the directory (comma separated) or value. <i>buffer_length</i> returns the length of the value/string in <i>buffer</i></dd> 
<dt><i>Returns</i></dt> 
<dd>number of bytes on success. -1 on error (and <i>errno</i> is set).</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd> 
<dt><i>Important note</i></dt> 
<dd><i>buffer</i> is allocated ( with malloc ) by <i>OW_get</i> but must be freed in your program. See <b>malloc (3)</b> and <b>free (3)</b></dd>
</dl> <h3>OW_lread</h3>
<p><i>OW_lread</i> is used to read 1-wire memory chips. Think of it as a combination of <i>lseek</i> and <i>read</i> It allows random-access to the memory, specifying location and length. Unlike <i>OW_get</i> directories cannot be obtained and the buffer must be pre-allocated rather than allocated by the routine. <i>buffer</i> must be at least <i>size</i> length.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>path</i> is the path to the file (property). <i>buffer</i> is the (pre-allocated) memory area where the value will be placed. <i>size</i> is the length of bytes requested. <i>offset</i> is the position in file to start reading.</dd> 
<dt><i>Returns</i></dt> 
<dd>number of bytes on success. -1 on error (and <i>errno</i> is set).</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_put</h3>
<p><i>OW_put</i> is an easy way to write to 1-wire chips.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>path</i> is the path to the file (property). <i>buffer</i> is the value to be written. <i>buffer_length</i> is the length of the value <i>buffer.</i> <i>Returns</i> number of bytes on success. -1 on error (and <i>errno</i> is set).</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_lwrite</h3>
<p><i>OW_lwrite</i> is the companion of <i>OW_lread.</i> It allows writing to arbitrary positions in 1-wire memory. Think of it as a combination of <i>lseek</i> and <i>write.</i> <i>buffer</i> must be at least <i>size</i> length.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>path</i> is the path to the file (property). <i>buffer</i> is the data to be written. <i>size</i> is the length of bytes to be written. <i>offset</i> is the position in file to start writing.</dd> 
<dt><i>Returns</i></dt> 
<dd>number of bytes on success. -1 on error (and <i>errno</i> is set).</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before accessing the 1-wire bus. <i>OW_finish</i> is optional.</dd>
</dl> <h3>OW_set_error_level</h3>
<p><i>OW_set_error_level</i> sets the debug output to a certain level. 0 is default, and higher value gives more output. <br/> (0=default, 1=err_connect, 2=err_call, 3=err_data, 4=err_detail, 5=err_debug, 6=err_beyond)</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>params</i> is the level. Should be an integer.</dd> 
<dt><i>Returns</i></dt> 
<dd>None</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before setting the level, since <i>init</i> defaults to level 0.</dd>
</dl> <h3>OW_set_error_print</h3>
<p><i>OW_set_error_print</i> sets where the debug output should be directed. 0=mixed output, 1=syslog, 2=console.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd><i>params</i> is the level. Should be an integer between 0 and 2.</dd> 
<dt><i>Returns</i></dt> 
<dd>None</dd> 
<dt><i>Sequence</i></dt> 
<dd>One of the <i>init</i> functions must be called before setting the level, since <i>init</i> defaults to 0 (mixed output).</dd>
</dl> <h3>OW_finish</h3>
<p><i>OW_finish</i> cleans up the <i>OWFS</i> 1-wire routines, releases devices and memory.</p>
<dl> 
<dt><i>Arguments</i></dt> 
<dd>None.</dd> 
<dt><i>Returns</i></dt> 
<dd>None</dd> 
<dt><i>Sequence</i></dt> 
<dd><i>OW_finish</i> is optional since cleanup is automatic on program exit.</dd>
</dl> <h2>DESCRIPTION</h2> <h3>1-Wire</h3>
<p><i>1-wire</i> is a wiring protocol and series of devices designed and manufactured by Dallas Semiconductor, Inc. The bus is a low-power low-speed low-connector scheme where the data line can also provide power.</p>
<p>Each device is uniquely and unalterably numbered during manufacture. There are a wide variety of devices, including memory, sensors (humidity, temperature, voltage, contact, current), switches, timers and data loggers. More complex devices (like thermocouple sensors) can be built with these basic devices. There are also 1-wire devices that have encryption included.</p>
<p>The 1-wire scheme uses a single <i>bus master</i> and multiple <i>slaves</i> on the same wire. The bus master initiates all communication. The slaves can be individually discovered and addressed using their unique ID.</p>
<p>Bus masters come in a variety of configurations including serial, parallel, i2c, network or USB adapters.</p> <h3>OWFS design</h3>
<p><i>OWFS</i> is a suite of programs that designed to make the 1-wire bus and its devices easily accessible. The underlying principle is to create a virtual filesystem, with the unique ID being the directory, and the individual properties of the device are represented as simple files that can be read and written.</p>
<p>Details of the individual slave or master design are hidden behind a consistent interface. The goal is to provide an easy set of tools for a software designer to create monitoring or control applications. There are some performance enhancements in the implementation, including data caching, parallel access to bus masters, and aggregation of device communication. Still the fundamental goal has been ease of use, flexibility and correctness rather than speed.</p> <h3>libowcapi</h3>
<p><b>libowcapi (1)</b> is an encapsulation of the full <b>libow</b> library for C programs.</p>
<p><b>libowcapi (1)</b> allows a C program to use <i>OWFS</i> principles (consistent naming scheme, multiple adapters, devices, and compatibility) directly from a C program. There are analogous modules for other programming languages:</p>
<dl> 
<dt><i>C</i></dt> 
<dd>libowcapi</dd> 
<dt><i>perl</i></dt> 
<dd>owperl</dd> 
<dt><i>php</i></dt> 
<dd>owphp</dd> 
<dt><i>python</i></dt> 
<dd>owpython</dd> 
<dt><i>tcl</i></dt> 
<dd>owtcl</dd>
</dl> <h2>EXAMPLE</h2>
<p>/* Simple directory listing -- no error checking */ <br/> #include &lt;owcapi.h&gt; <br/> unsigned char * buf; <br/> size_t s ; <br/> OW_init(&quot;/dev/ttyS0&quot;); <br/> OW_set_error_print(&quot;2&quot;); <br/> OW_set_error_level(&quot;6&quot;); <br/> OW_get(&quot;/&quot;,&amp;buf,&amp;s) ; <br/> printf(&quot;Directory %s0,buf); <br/> free(buf); <br/> OW_finish() ;</p> <h2>SEE ALSO</h2> <h3>Programs</h3>
<p><b>owfs (1) owhttpd (1) owftpd (1) owserver (1)</b> <b>owdir (1) owread (1) owwrite (1) owpresent (1)</b> <b>owtap (1)</b></p> <h3>Configuration and testing</h3>
<p><b>owfs (5) owtap (1) owmon (1)</b></p> <h3>Language bindings</h3>
<p><b>owtcl (3) owperl (3) owcapi (3)</b></p> <h3>Clocks</h3>
<p><b>DS1427 (3) DS1904(3) DS1994 (3) DS2404 (3) DS2404S (3) DS2415 (3) DS2417 (3)</b></p> <h3>ID</h3>
<p><b>DS2401 (3) DS2411 (3) DS1990A (3)</b></p> <h3>Memory</h3>
<p><b>DS1982 (3) DS1985 (3) DS1986 (3) DS1991 (3) DS1992 (3) DS1993 (3) DS1995 (3) DS1996 (3) DS2430A (3) DS2431 (3) DS2433 (3) DS2502 (3) DS2506 (3) DS28E04 (3) DS28EC20 (3)</b></p> <h3>Switches</h3>
<p><b>DS2405 (3) DS2406 (3) DS2408 (3) DS2409 (3) DS2413 (3) DS28EA00 (3)</b></p> <h3>Temperature</h3>
<p><b>DS1822 (3) DS1825 (3) DS1820 (3) DS18B20 (3) DS18S20 (3) DS1920 (3) DS1921 (3) DS1821 (3) DS28EA00 (3) DS28E04 (3)</b></p> <h3>Humidity</h3>
<p><b>DS1922 (3)</b></p> <h3>Voltage</h3>
<p><b>DS2450 (3)</b></p> <h3>Resistance</h3>
<p><b>DS2890 (3)</b></p> <h3>Multifunction (current, voltage, temperature)</h3>
<p><b>DS2436 (3) DS2437 (3) DS2438 (3) DS2751 (3) DS2755 (3) DS2756 (3) DS2760 (3) DS2770 (3) DS2780 (3) DS2781 (3) DS2788 (3) DS2784 (3)</b></p> <h3>Counter</h3>
<p><b>DS2423 (3)</b></p> <h3>LCD Screen</h3>
<p><b>LCD (3) DS2408 (3)</b></p> <h3>Crypto</h3>
<p><b>DS1977 (3)</b></p> <h3>Pressure</h3>
<p><b>DS2406 (3) -- TAI8570</b></p> <h2>AVAILABILITY</h2>
<p>http://www.owfs.org</p> <h2>AUTHOR</h2>
<p>Paul Alfille (paul.alfille@gmail.com)</p>
