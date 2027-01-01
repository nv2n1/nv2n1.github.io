---
title: "FDEV_SETUP_STREAM(3)"
name: "fdev_setup_stream"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fdev_setup_stream/"
description: "avr_stdio – <stdio.h>: Standard IO facilities"
---

<p>avr_stdio – &lt;stdio.h&gt;: Standard IO facilities</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define stdin (__iob[0])
#define stdout (__iob[1])
#define stderr (__iob[2])
#define EOF (-1)
#define fdev_set_udata(stream, u)
#define fdev_get_udata(stream)
#define fdev_setup_stream(stream, put, get, rwflag)
#define _FDEV_SETUP_READ __SRD
#define _FDEV_SETUP_WRITE __SWR
#define _FDEV_SETUP_RW (__SRD|__SWR)
#define _FDEV_ERR (-1)
#define _FDEV_EOF (-2)
#define FDEV_SETUP_STREAM(put, get, rwflag)
#define fdev_close()
#define putc(__c, __stream)
#define putchar(__c)
#define getc(__stream)
#define getchar()</code></pre><h3>Typedefs</h3><pre><code>typedef struct __file FILE</code></pre><h3>Functions</h3><pre><code>int fclose (FILE *__stream)
int vfprintf (FILE *__stream, const char *__fmt, va_list __ap)
int vfprintf_P (FILE *__stream, const char *__fmt, va_list __ap)
int fputc (int __c, FILE *__stream)
int printf (const char *__fmt,...)
int printf_P (const char *__fmt,...)
int vprintf (const char *__fmt, va_list __ap)
int sprintf (char *__s, const char *__fmt,...)
int sprintf_P (char *__s, const char *__fmt,...)
int snprintf (char *__s, size_t __n, const char *__fmt,...)
int snprintf_P (char *__s, size_t __n, const char *__fmt,...)
int vsprintf (char *__s, const char *__fmt, va_list ap)
int vsprintf_P (char *__s, const char *__fmt, va_list ap)
int vsnprintf (char *__s, size_t __n, const char *__fmt, va_list ap)
int vsnprintf_P (char *__s, size_t __n, const char *__fmt, va_list ap)
int fprintf (FILE *__stream, const char *__fmt,...)
int fprintf_P (FILE *__stream, const char *__fmt,...)
int fputs (const char *__str, FILE *__stream)
int fputs_P (const char *__str, FILE *__stream)
int puts (const char *__str)
int puts_P (const char *__str)
size_t fwrite (const void *__ptr, size_t __size, size_t __nmemb, FILE *__stream)
int fgetc (FILE *__stream)
int ungetc (int __c, FILE *__stream)
char * fgets (char *__str, int __size, FILE *__stream)
char * gets (char *__str)
size_t fread (void *__ptr, size_t __size, size_t __nmemb, FILE *__stream)
void clearerr (FILE *__stream)
int feof (FILE *__stream)
int ferror (FILE *__stream)
int vfscanf (FILE *__stream, const char *__fmt, va_list __ap)
int vfscanf_P (FILE *__stream, const char *__fmt, va_list __ap)
int fscanf (FILE *__stream, const char *__fmt,...)
int fscanf_P (FILE *__stream, const char *__fmt,...)
int scanf (const char *__fmt,...)
int scanf_P (const char *__fmt,...)
int vscanf (const char *__fmt, va_list __ap)
int sscanf (const char *__buf, const char *__fmt,...)
int sscanf_P (const char *__buf, const char *__fmt,...)
int fflush (FILE *stream)
FILE * fdevopen (int(*put)(char, FILE *), int(*get)(FILE *))</code></pre><h2>Detailed Description</h2>
<pre>#include &lt;stdio.h&gt; 
</pre> <h3>Introduction to the Standard IO facilities</h3>
<p>This file declares the standard IO facilities that are implemented in AVR-LibC. Due to the nature of the underlying hardware, only a limited subset of standard IO is implemented. There is no actual file implementation available, so only device IO can be performed. Since there's no operating system, the application needs to provide enough details about their devices in order to make them usable by the standard IO facilities.</p>

<p>Due to space constraints, some functionality has not been implemented at all (like some of the printf conversions that have been left out). Nevertheless, potential users of this implementation should be warned: the printf and scanf families of functions, although usually associated with presumably simple things like the famous &quot;Hello, world!&quot; program, are actually fairly complex which causes their inclusion to eat up a fair amount of code space. Also, they are not fast due to the nature of interpreting the format string at run-time. Whenever possible, resorting to the (sometimes non-standard) predetermined conversion facilities that are offered by AVR-LibC will usually cost much less in terms of speed and code size.</p>
 <h3>Tunable options for code size vs. feature set</h3>
<p>In order to allow programmers a code size vs. functionality tradeoff, the function <b>vfprintf()</b> which is the heart of the printf family can be selected in different flavours using linker options. See the documentation of <b>vfprintf()</b> for a detailed description. The same applies to <b>vfscanf()</b> and the scanf family of functions.</p>
 <h3>Outline of the chosen API</h3>
<p>The standard streams stdin, stdout, and stderr are provided, but contrary to the C standard, since AVR-LibC has no knowledge about applicable devices, these streams are not already pre-initialized at application startup. Also, since there is no notion of &quot;file&quot; whatsoever to AVR-LibC, there is no function fopen() that could be used to associate a stream to some device. (See <b>note 1</b>.) Instead, the function <b>fdevopen()</b><b> is provided to associate a stream to a device, where the device needs to provide a function to send a character, to receive a character, or both. There is no differentiation between &quot;text&quot; and &quot;binary&quot; streams inside AVR-LibC. Character </b>\n<b> is sent literally down to the device's </b>put()<b> function. If the device requires a carriage return (</b>\r<b>) character to be sent before the linefeed, its </b>put()<b> routine must implement this (see </b><b>note 2</b><b>).</b></p>

<p>As an alternative method to <b>fdevopen()</b>, the macro <b>fdev_setup_stream()</b> might be used to setup a user-supplied <b>FILE</b> structure.</p>

<p>It should be noted that the automatic conversion of a newline character into a carriage return - newline sequence breaks binary transfers. If binary transfers are desired, no automatic conversion should be performed, but instead any string that aims to issue a CR-LF sequence must use &quot;\r\n&quot; explicitly.</p>

<p>For convenience, the first call to <b>fdevopen()</b><b> that opens a stream for reading will cause the resulting stream to be aliased to </b>stdin<b>. Likewise, the first call to </b><b>fdevopen()</b><b> that opens a stream for writing will cause the resulting stream to be aliased to both, </b>stdout<b>, and </b>stderr<b>. Thus, if the open was done with both, read and write intent, all three standard streams will be identical. Note that these aliases are indistinguishable from each other, thus calling </b><b>fclose()</b><b> on such a stream will also effectively close all of its aliases (</b><b>note 3</b><b>).</b></p>

<p>It is possible to tie additional user data to a stream, using <b>fdev_set_udata()</b>. The backend put and get functions can then extract this user data using <b>fdev_get_udata()</b>, and act appropriately. For example, a single put function could be used to talk to two different UARTs that way, or the put and get functions could keep internal state between calls there.</p>
 <h3>Format strings in flash ROM</h3>
<p>All the printf and scanf family functions come in two flavours: the standard name, where the format string is expected to be in SRAM, as well as a version with the suffix &quot;_P&quot; where the format string is expected to reside in the flash ROM. The macro <b>PSTR</b> (explained in <b>&lt;avr/pgmspace.h&gt;: Program Space Utilities</b>) becomes very handy for declaring these format strings.</p>
 <h3>Running stdio without malloc()</h3>
<p>By default, <b>fdevopen()</b> requires malloc(). As this is often not desired in the limited environment of a microcontroller, an alternative option is provided to run completely without malloc().</p>

<p>The macro <b>fdev_setup_stream()</b> is provided to prepare a user-supplied <b>FILE</b> buffer for operation with stdio.</p>
 <h3>Example</h3>
<pre>#include &lt;stdio.h&gt;
static int uart_putchar(char c, FILE *stream);
static FILE mystdout = FDEV_SETUP_STREAM(uart_putchar, NULL,
                                         _FDEV_SETUP_WRITE);
static int
uart_putchar(char c, FILE *stream)
{
  if (c == '\n')
    uart_putchar('\r', stream);
  loop_until_bit_is_set(UCSRA, UDRE);
  UDR = c;
  return 0;
}
int
main(void)
{
  init_uart();
  stdout = &amp;mystdout;
  printf(&quot;Hello, world!\n&quot;);
  return 0;
}</pre>
<p>This example uses the initializer form <b>FDEV_SETUP_STREAM()</b> rather than the function-like <b>fdev_setup_stream()</b>, so all data initialization happens during C start-up.</p>

<p>If streams initialized that way are no longer needed, they can be destroyed by first calling the macro <b>fdev_close()</b>, and then destroying the object itself. No call to <b>fclose()</b> should be issued for these streams. While calling <b>fclose()</b> itself is harmless, it will cause an undefined reference to free() and thus cause the linker to link the malloc module into the application.</p>
 <h3>Notes</h3>
<dl> 
<dt><b>Note 1: </b></dt> 
 
 
<dd>It might have been possible to implement a device abstraction that is compatible with fopen() but since this would have required to parse a string, and to take all the information needed either out of this string, or out of an additional table that would need to be provided by the application, this approach was not taken.  </dd> 
<dt><b>Note 2: </b></dt> 
 
 
<dd>This basically follows the Unix approach: if a device such as a terminal needs special handling, it is in the domain of the terminal device driver to provide this functionality. Thus, a simple function suitable as put() for <b>fdevopen()</b><b> that talks to a UART interface might look like this:</b>  </dd>
</dl>

<pre>int
uart_putchar(char c, FILE *stream)
{
  if (c == '\n')
    uart_putchar('\r', stream);
  loop_until_bit_is_set(UCSRA, UDRE);
  UDR = c;
  return 0;
}</pre>

<dl> 
<dt><b>Note 3: </b></dt> 
 
 
<dd>This implementation has been chosen because the cost of maintaining an alias is considerably smaller than the cost of maintaining full copies of each stream. Yet, providing an implementation that offers the complete set of standard streams was deemed to be useful. Not only that writing <b>printf()</b><b> instead of </b>fprintf(mystream, ...)<b> saves typing work, but since avr-gcc needs to resort to pass all arguments of variadic functions on the stack (as opposed to passing them in registers for functions that take a fixed number of parameters), the ability to pass one parameter less by implying </b>stdin<b> or stdout will also save some execution time.</b>  </dd>
</dl> <h2>Macro Definition Documentation</h2> <h3>#define _FDEV_EOF (-2)</h3>
<p>Return code for an end-of-file condition during device read.</p>

<p>To be used in the get function of <b>fdevopen()</b>.</p> <h3>#define _FDEV_ERR (-1)</h3>
<p>Return code for an error condition during device read.</p>

<p>To be used in the get function of <b>fdevopen()</b>.</p> <h3>#define _FDEV_SETUP_READ __SRD</h3>
<p><b>fdev_setup_stream()</b> with read intent</p> <h3>#define _FDEV_SETUP_RW (__SRD|__SWR)</h3>
<p><b>fdev_setup_stream()</b> with read/write intent</p> <h3>#define _FDEV_SETUP_WRITE __SWR</h3>
<p><b>fdev_setup_stream()</b> with write intent</p> <h3>#define EOF (-1)</h3>
<p>EOF declares the value that is returned by various standard IO functions in case of an error. Since the AVR platform (currently) doesn't contain an abstraction for actual files, its origin as &quot;end of file&quot; is somewhat meaningless here.</p> <h3>#define fdev_close()</h3>
<p>This macro frees up any library resources that might be associated with stream. It should be called if stream is no longer needed, right before the application is going to destroy the stream object itself.</p>

<p>(Currently, this macro evaluates to nothing, but this might change in future versions of the library.)</p> <h3>#define fdev_get_udata( stream)</h3>
<p><b>Value:</b></p>
<pre>((stream)-&gt;udata)</pre>

<p>This macro retrieves a pointer to user defined data from a <b>FILE</b> stream object.</p> <h3>#define fdev_set_udata( stream, u)</h3>
<p><b>Value:</b></p>
<pre>do { (stream)-&gt;udata = u; } while(0)</pre>

<p>This macro inserts a pointer to user defined data into a <b>FILE</b> stream object.</p>

<p>The user data can be useful for tracking state in the put and get functions supplied to the <b>fdevopen()</b> function.</p> <h3>#define FDEV_SETUP_STREAM( put, get, rwflag)</h3>
<p>Initializer for a user-supplied stdio stream. This macro acts similar to <b>fdev_setup_stream()</b>, but it is to be used as the initializer of a variable of type <b>FILE</b>.</p>

<p>The remaining arguments are to be used as explained in <b>fdev_setup_stream()</b>.</p> <h3>#define fdev_setup_stream( stream, put, get, rwflag)</h3>
<p>Setup a user-supplied buffer as an stdio stream. This macro takes a user-supplied buffer stream, and sets it up as a stream that is valid for stdio operations, similar to one that has been obtained dynamically from <b>fdevopen()</b>. The buffer to setup must be of type <b>FILE</b>.</p>

<p>The arguments put and get are identical to those that need to be passed to <b>fdevopen()</b>.</p>

<p>The rwflag argument can take one of the values <b>_FDEV_SETUP_READ</b>, <b>_FDEV_SETUP_WRITE</b>, or <b>_FDEV_SETUP_RW</b>, for read, write, or read/write intent, respectively.</p>

<p><b>Note</b></p>
<p>No assignments to the standard streams will be performed by <b>fdev_setup_stream()</b>. If standard streams are to be used, these need to be assigned by the user. See also under <b>Running stdio without malloc()</b>.</p> <h3>#define getc( __stream)</h3>
<p><b>Value:</b></p>
<pre>fgetc(__stream)</pre>

<p>The macro getc used to be a &quot;fast&quot; macro implementation with a functionality identical to <b>fgetc()</b>. For space constraints, in AVR-LibC, it is just an alias for fgetc.</p> <h3>#define getchar( void)</h3>
<p><b>Value:</b></p>
<pre>fgetc(stdin)</pre>

<p>The macro getchar reads a character from stdin. Return values and error handling is identical to <b>fgetc()</b>.</p> <h3>#define putc( __c, __stream)</h3>
<p><b>Value:</b></p>
<pre>fputc(__c, __stream)</pre>

<p>The macro putc used to be a &quot;fast&quot; macro implementation with a functionality identical to <b>fputc()</b>. For space constraints, in AVR-LibC, it is just an alias for fputc.</p> <h3>#define putchar( __c)</h3>
<p><b>Value:</b></p>
<pre>fputc(__c, stdout)</pre>

<p>The macro putchar sends character c to stdout.</p> <h3>#define stderr (__iob[2])</h3>
<p>Stream destined for error output. Unless specifically assigned, identical to stdout.</p>

<p>If stderr should point to another stream, the result of another <b>fdevopen()</b><b> must be explicitly assigned to it without closing the previous </b>stderr<b> (since this would also close </b>stdout<b>).</b></p> <h3>#define stdin (__iob[0])</h3>
<p>Stream that will be used as an input stream by the simplified functions that don't take a stream argument.</p>

<p>The first stream opened with read intent using <b>fdevopen()</b><b> will be assigned to </b>stdin<b>.</b></p> <h3>#define stdout (__iob[1])</h3>
<p>Stream that will be used as an output stream by the simplified functions that don't take a stream argument.</p>

<p>The first stream opened with write intent using <b>fdevopen()</b><b> will be assigned to both, </b>stdin<b>, and </b>stderr<b>.</b></p> <h2>Typedef Documentation</h2> <h3>typedef struct __file <b>FILE</b></h3>
<p><b>FILE</b><b> is the opaque structure that is passed around between the various standard IO functions.</b></p> <h2>Function Documentation</h2> <h3>void clearerr (<b>FILE</b> * __stream) [extern]</h3>
<p>Clear the error and end-of-file flags of stream.</p> <h3>int fclose (<b>FILE</b> * __stream) [extern]</h3>
<p>This function closes stream, and disallows and further IO to and from it.</p>

<p>When using <b>fdevopen()</b> to setup the stream, a call to <b>fclose()</b> is needed in order to free the internal resources allocated.</p>

<p>If the stream has been set up using <b>fdev_setup_stream()</b> or <b>FDEV_SETUP_STREAM()</b>, use <b>fdev_close()</b> instead.</p>

<p>It currently always returns 0 (for success).</p> <h3><b>FILE</b> * fdevopen (int(* put )(char, <b>FILE</b> *), int(* get )(<b>FILE</b> *))</h3>
<p>This function is a replacement for fopen().</p>

<p>It opens a stream for a device where the actual device implementation needs to be provided by the application. If successful, a pointer to the structure for the opened stream is returned. Reasons for a possible failure currently include that neither the put nor the get argument have been provided, thus attempting to open a stream with no IO intent at all, or that insufficient dynamic memory is available to establish a new stream.</p>

<p>If the put function pointer is provided, the stream is opened with write intent. The function passed as put shall take two arguments, the first a character to write to the device, and the second a pointer to <b>FILE</b>, and shall return 0 if the output was successful, and a nonzero value if the character could not be sent to the device.</p>

<p>If the get function pointer is provided, the stream is opened with read intent. The function passed as get shall take a pointer to <b>FILE</b> as its single argument, and return one character from the device, passed as an int type. If an error occurs when trying to read from the device, it shall return <b>_FDEV_ERR</b><b>. If an end-of-file condition was reached while reading from the device, </b><b>_FDEV_EOF</b><b> shall be returned.</b></p>

<p>If both functions are provided, the stream is opened with read and write intent.</p>

<p>The first stream opened with read intent is assigned to stdin, and the first one opened with write intent is assigned to both, stdout and stderr.</p>

<p><b>fdevopen()</b> uses <b>calloc()</b> (und thus malloc()) in order to allocate the storage for the new stream.</p>

<p><b>Note</b></p>
<p>If the macro __STDIO_FDEVOPEN_COMPAT_12 is declared before including &lt;<b>stdio.h</b>&gt;, a function prototype for <b>fdevopen()</b> will be chosen that is backwards compatible with AVR-LibC version 1.2 and before. This is solely intented for providing a simple migration path without the need to immediately change all source code. Do not use for new code.</p> <h3>int feof (<b>FILE</b> * __stream) [extern]</h3>
<p>Test the end-of-file flag of stream. This flag can only be cleared by a call to <b>clearerr()</b>.</p> <h3>int ferror (<b>FILE</b> * __stream) [extern]</h3>
<p>Test the error flag of stream. This flag can only be cleared by a call to <b>clearerr()</b>.</p> <h3>int fflush (<b>FILE</b> * stream) [extern]</h3>
<p>Flush stream.</p>

<p>This is a null operation provided for source-code compatibility only, as the standard IO implementation currently does not perform any buffering.</p> <h3>int fgetc (<b>FILE</b> * __stream) [extern]</h3>
<p>The function fgetc reads a character from stream. It returns the character, or EOF in case end-of-file was encountered or an error occurred. The routines <b>feof()</b> or <b>ferror()</b> must be used to distinguish between both situations.</p> <h3>char * fgets (char * __str, int __size, <b>FILE</b> * __stream) [extern]</h3>
<p>Read at most size - 1 bytes from stream, until a newline character was encountered, and store the characters in the buffer pointed to by str. Unless an error was encountered while reading, the string will then be terminated with a NUL character.</p>

<p>If an error was encountered, the function returns NULL and sets the error flag of stream, which can be tested using <b>ferror()</b>. Otherwise, a pointer to the string will be returned.</p> <h3>int fprintf (<b>FILE</b> * __stream, const char * __fmt, ...) [extern]</h3>
<p>The function fprintf performs formatted output to stream. See <b>vfprintf()</b><b> for details.</b></p> <h3>int fprintf_P (<b>FILE</b> * __stream, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>fprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int fputc (int __c, <b>FILE</b> * __stream) [extern]</h3>
<p>The function fputc sends the character c (though given as type int) to stream. It returns the character, or EOF in case an error occurred.</p> <h3>int fputs (const char * __str, <b>FILE</b> * __stream) [extern]</h3>
<p>Write the string pointed to by str to stream stream.</p>

<p>Returns 0 on success and EOF on error.</p> <h3>int fputs_P (const char * __str, <b>FILE</b> * __stream) [extern]</h3>
<p>Variant of <b>fputs()</b> where str resides in program memory.</p> <h3>size_t fread (void * __ptr, size_t __size, size_t __nmemb, <b>FILE</b> * __stream) [extern]</h3>
<p>Read nmemb objects, size bytes each, from stream, to the buffer pointed to by ptr.</p>

<p>Returns the number of objects successfully read, i. e. nmemb unless an input error occured or end-of-file was encountered. <b>feof()</b> and <b>ferror()</b> must be used to distinguish between these two conditions.</p> <h3>int fscanf (<b>FILE</b> * __stream, const char * __fmt, ...) [extern]</h3>
<p>The function fscanf performs formatted input, reading the input data from stream.</p>

<p>See <b>vfscanf()</b> for details.</p> <h3>int fscanf_P (<b>FILE</b> * __stream, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>fscanf()</b> using a fmt string in program memory.</p> <h3>size_t fwrite (const void * __ptr, size_t __size, size_t __nmemb, <b>FILE</b> * __stream) [extern]</h3>
<p>Write nmemb objects, size bytes each, to stream. The first byte of the first object is referenced by ptr.</p>

<p>Returns the number of objects successfully written, i. e. nmemb unless an output error occured.</p> <h3>char * gets (char * __str) [extern]</h3>
<p>Similar to <b>fgets()</b> except that it will operate on stream stdin, and the trailing newline (if any) will not be stored in the string. It is the caller's responsibility to provide enough storage to hold the characters read.</p> <h3>int printf (const char * __fmt, ...) [extern]</h3>
<p>The function printf performs formatted output to stream stdout. See <b>vfprintf()</b><b> for details.</b></p> <h3>int printf_P (const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>printf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int puts (const char * __str) [extern]</h3>
<p>Write the string pointed to by str, and a trailing newline character, to stdout.</p> <h3>int puts_P (const char * __str) [extern]</h3>
<p>Variant of <b>puts()</b> where str resides in program memory.</p> <h3>int scanf (const char * __fmt, ...) [extern]</h3>
<p>The function scanf performs formatted input from stream stdin.</p>

<p>See <b>vfscanf()</b> for details.</p> <h3>int scanf_P (const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>scanf()</b> where fmt resides in program memory.</p> <h3>int snprintf (char * __s, size_t __n, const char * __fmt, ...) [extern]</h3>
<p>Like <b>sprintf()</b><b>, but instead of assuming </b>s<b> to be of infinite size, no more than </b>n<b> characters (including the trailing NUL character) will be converted to </b>s<b>.</b></p>

<p>Returns the number of characters that would have been written to s if there were enough space.</p> <h3>int snprintf_P (char * __s, size_t __n, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>snprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int sprintf (char * __s, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>printf()</b><b> that sends the formatted characters to string </b>s<b>.</b></p> <h3>int sprintf_P (char * __s, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>sprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int sscanf (const char * __buf, const char * __fmt, ...) [extern]</h3>
<p>The function sscanf performs formatted input, reading the input data from the buffer pointed to by buf.</p>

<p>See <b>vfscanf()</b> for details.</p> <h3>int sscanf_P (const char * __buf, const char * __fmt, ...) [extern]</h3>
<p>Variant of <b>sscanf()</b> using a fmt string in program memory.</p> <h3>int ungetc (int __c, <b>FILE</b> * __stream) [extern]</h3>
<p>The <b>ungetc()</b> function pushes the character c (converted to an unsigned char) back onto the input stream pointed to by stream. The pushed-back character will be returned by a subsequent read on the stream.</p>

<p>Currently, only a single character can be pushed back onto the stream.</p>

<p>The <b>ungetc()</b> function returns the character pushed back after the conversion, or EOF if the operation fails. If the value of the argument c character equals EOF, the operation will fail and the stream will remain unchanged.</p> <h3>int vfprintf (<b>FILE</b> * __stream, const char * __fmt, va_list __ap) [extern]</h3>
<p>vfprintf is the central facility of the printf family of functions. It outputs values to stream under control of a format string passed in fmt. The actual values to print are passed as a variable argument list ap.</p>

<p>vfprintf returns the number of characters written to stream, or EOF in case of an error. Currently, this will only happen if stream has not been opened with write intent.</p>

<p>The format string is composed of zero or more directives: ordinary characters (not %), which are copied unchanged to the output stream; and conversion specifications, each of which results in fetching zero or more subsequent arguments. Each conversion specification is introduced by the % character. The arguments must properly correspond (after type promotion) with the conversion specifier. After the %, the following appear in sequence:</p>

<dl> 
<dt>•</dt> 
<dd>Zero or more of the following flags:</dd>
</dl>
<dl> 
<dt> •</dt> 
<dd># The value should be converted to an &quot;alternate form&quot;. For c, d, i, s, and u conversions, this option has no effect. For o conversions, the precision of the number is increased to force the first character of the output string to a zero (except if a zero value is printed with an explicit precision of zero). For x and X conversions, a non-zero result has the string `0x' (or `0X' for X conversions) prepended to it.</dd> 
<dt> •</dt> 
<dd>0 (zero) Zero padding. For all conversions, the converted value is padded on the left with zeros rather than blanks. If a precision is given with a numeric conversion (d, i, o, u, i, x, and X), the 0 flag is ignored.</dd> 
<dt> •</dt> 
<dd>- A negative field width flag; the converted value is to be left adjusted on the field boundary. The converted value is padded on the right with blanks, rather than on the left with blanks or zeros. A - overrides a 0 if both are given.</dd> 
<dt> •</dt> 
 
<dt> •</dt> 
<dd>+ A sign must always be placed before a number produced by a signed conversion. A + overrides a space if both are used.</dd>
</dl>
<ul> <li>An optional decimal digit string specifying a minimum field width. If the converted value has fewer characters than the field width, it will be padded with spaces on the left (or right, if the left-adjustment flag has been given) to fill out the field width.</li> <li>An optional precision, in the form of a period . followed by an optional digit string. If the digit string is omitted, the precision is taken as zero. This gives the minimum number of digits to appear for d, i, o, u, x, and X conversions, or the maximum number of characters to be printed from a string for s conversions.</li> <li>An optional l or h length modifier, that specifies that the argument for the d, i, o, u, x, or X conversion is a &quot;long int&quot; rather than int. The h is ignored, as &quot;short int&quot; is equivalent to int.</li> <li>A character that specifies the type of conversion to be applied.</li>
</ul>
<p>The conversion specifiers and their meanings are:</p>

<ul> <li>diouxX The int (or appropriate variant) argument is converted to signed decimal (d and i), unsigned octal (o), unsigned decimal (u), or unsigned hexadecimal (x and X) notation. The letters &quot;abcdef&quot; are used for x conversions; the letters &quot;ABCDEF&quot; are used for X conversions. The precision, if any, gives the minimum number of digits that must appear; if the converted value requires fewer digits, it is padded on the left with zeros.</li> <li>p The void * argument is taken as an unsigned integer, and converted similarly as a %#x command would do.</li> <li>c The int argument is converted to an &quot;unsigned char&quot;, and the resulting character is written.</li> <li>s The &quot;char *&quot; argument is expected to be a pointer to an array of character type (pointer to a string). Characters from the array are written up to (but not including) a terminating NUL character; if a precision is specified, no more than the number specified are written. If a precision is given, no null character need be present; if the precision is not specified, or is greater than the size of the array, the array must contain a terminating NUL character.</li> <li>% A % is written. No argument is converted. The complete conversion specification is &quot;%%&quot;.</li> <li>eE The double argument is rounded and converted in the format &quot;[-]d.ddde±dd&quot; where there is one digit before the decimal-point character and the number of digits after it is equal to the precision; if the precision is missing, it is taken as 6; if the precision is zero, no decimal-point character appears. An <i>E</i> conversion uses the letter 'E' (rather than 'e') to introduce the exponent. The exponent always contains two digits; if the value is zero, the exponent is 00.</li> <li>fF The double argument is rounded and converted to decimal notation in the format &quot;[-]ddd.ddd&quot;, where the number of digits after the decimal-point character is equal to the precision specification. If the precision is missing, it is taken as 6; if the precision is explicitly zero, no decimal-point character appears. If a decimal point appears, at least one digit appears before it.</li> <li>gG The double argument is converted in style f or e (or F or E for G conversions). The precision specifies the number of significant digits. If the precision is missing, 6 digits are given; if the precision is zero, it is treated as 1. Style e is used if the exponent from its conversion is less than -4 or greater than or equal to the precision. Trailing zeros are removed from the fractional part of the result; a decimal point appears only if it is followed by at least one digit.</li> <li>S Similar to the s format, except the pointer is expected to point to a program-memory (ROM) string instead of a RAM string.</li>
</ul>
<p>In no case does a non-existent or small field width cause truncation of a numeric field; if the result of a conversion is wider than the field width, the field is expanded to contain the conversion result.</p>

<p>Since the full implementation of all the mentioned features becomes fairly large, three different flavours of <b>vfprintf()</b> can be selected using linker options. The default <b>vfprintf()</b> implements all the mentioned functionality except floating point conversions. A minimized version of <b>vfprintf()</b> is available that only implements the very basic integer and string conversion facilities, but only the # additional option can be specified using conversion flags (these flags are parsed correctly from the format specification, but then simply ignored). This version can be requested using the following <b>compiler options</b>:</p>

<pre>-Wl,-u,vfprintf -lprintf_min</pre>
<p>If the full functionality including the floating point conversions is required, the following options should be used:</p>

<pre>-Wl,-u,vfprintf -lprintf_flt -lm</pre>
<p><b>Limitations:</b></p> 
<dl> 
<dt>•</dt> 
<dd>The specified width and precision can be at most 255.</dd>
</dl> <p><b>Notes:</b></p> 
<ul> <li>For floating-point conversions, if you link default or minimized version of <b>vfprintf()</b>, the symbol ? will be output and double argument will be skipped. So you output below will not be crashed. For default version the width field and the &quot;pad to left&quot; ( symbol minus ) option will work in this case.</li> <li>The hh length modifier is ignored (char argument is promouted to int). More exactly, this realization does not check the number of h symbols.</li> <li>But the ll length modifier will to abort the output, as this realization does not operate long long arguments.</li> <li>The variable width or precision field (an asterisk * symbol) is not realized and will to abort the output.</li>
</ul> <h3>int vfprintf_P (<b>FILE</b> * __stream, const char * __fmt, va_list __ap) [extern]</h3>
<p>Variant of <b>vfprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int vfscanf (<b>FILE</b> * stream, const char * fmt, va_list ap) [extern]</h3>
<p>Formatted input. This function is the heart of the <b>scanf</b> family of functions.</p>

<p>Characters are read from <i>stream</i> and processed in a way described by <i>fmt</i>. Conversion results will be assigned to the parameters passed via <i>ap</i>.</p>

<p>The format string <i>fmt</i> is scanned for conversion specifications. Anything that doesn't comprise a conversion specification is taken as text that is matched literally against the input. White space in the format string will match any white space in the data (including none), all other characters match only itself. Processing is aborted as soon as the data and format string no longer match, or there is an error or end-of-file condition on <i>stream</i>.</p>

<p>Most conversions skip leading white space before starting the actual conversion.</p>

<p>Conversions are introduced with the character <b>%</b>. Possible options can follow the <b>%</b>:</p>

<ul> <li>a * indicating that the conversion should be performed but the conversion result is to be discarded; no parameters will be processed from ap,</li> <li>the character h indicating that the argument is a pointer to short int (rather than int),</li> <li>the 2 characters hh indicating that the argument is a pointer to char (rather than int).</li> <li>the character l indicating that the argument is a pointer to long int (rather than int, for integer type conversions), or a pointer to float (for floating point conversions),</li>
</ul>
<p>In addition, a maximal field width may be specified as a nonzero positive decimal integer, which will restrict the conversion to at most this many characters from the input stream. This field width is limited to at most 255 characters which is also the default value (except for the c conversion that defaults to 1).</p>

<p>The following conversion flags are supported:</p>

<ul> <li>% Matches a literal % character. This is not a conversion.</li> <li>d Matches an optionally signed decimal integer; the next pointer must be a pointer to int.</li> <li>i Matches an optionally signed integer; the next pointer must be a pointer to int. The integer is read in base 16 if it begins with <b>0x</b> or <b>0X</b>, in base 8 if it begins with <b>0</b>, and in base 10 otherwise. Only characters that correspond to the base are used.</li> <li>o Matches an octal integer; the next pointer must be a pointer to unsigned int.</li> <li>u Matches an optionally signed decimal integer; the next pointer must be a pointer to unsigned int.</li> <li>x Matches an optionally signed hexadecimal integer; the next pointer must be a pointer to unsigned int.</li> <li>f Matches an optionally signed floating-point number; the next pointer must be a pointer to float.</li> <li>e, g, F, E, G Equivalent to f.</li> <li>s Matches a sequence of non-white-space characters; the next pointer must be a pointer to char, and the array must be large enough to accept all the sequence and the terminating NUL character. The input string stops at white space or at the maximum field width, whichever occurs first.</li> <li>c Matches a sequence of width count characters (default 1); the next pointer must be a pointer to char, and there must be enough room for all the characters (no terminating NUL is added). The usual skip of leading white space is suppressed. To skip white space first, use an explicit space in the format.</li> <li>[ Matches a nonempty sequence of characters from the specified set of accepted characters; the next pointer must be a pointer to char, and there must be enough room for all the characters in the string, plus a terminating NUL character. The usual skip of leading white space is suppressed. The string is to be made up of characters in (or not in) a particular set; the set is defined by the characters between the open bracket [ character and a close bracket ] character. The set excludes those characters if the first character after the open bracket is a circumflex ^. To include a close bracket in the set, make it the first character after the open bracket or the circumflex; any other position will end the set. The hyphen character - is also special; when placed between two other characters, it adds all intervening characters to the set. To include a hyphen, make it the last character before the final close bracket. For instance, [^]0-9-] means the set of <i>everything except close bracket, zero through nine, and hyphen</i>. The string ends with the appearance of a character not in the (or, with a circumflex, in) set or when the field width runs out. Note that usage of this conversion enlarges the stack expense.</li> <li>p Matches a pointer value (as printed by p in <b>printf()</b>); the next pointer must be a pointer to void.</li> <li>n Nothing is expected; instead, the number of characters consumed thus far from the input is stored through the next pointer, which must be a pointer to int. This is not a conversion, although it can be suppressed with the * flag.  </li>
</ul>
<p>These functions return the number of input items assigned, which can be fewer than provided for, or even zero, in the event of a matching failure. Zero indicates that, while there was input available, no conversions were assigned; typically this is due to an invalid input character, such as an alphabetic character for a d conversion. The value EOF is returned if an input failure occurs before any conversion such as an end-of-file occurs. If an error or end-of-file occurs after conversion has begun, the number of conversions which were successfully completed is returned.</p>

<p>By default, all the conversions described above are available except the floating-point conversions and the width is limited to 255 characters. The float-point conversion will be available in the extended version provided by the library libscanf_flt.a. Also in this case the width is not limited (exactly, it is limited to 65535 characters). To link a program against the extended version, use the following compiler flags in the link stage:</p>

<pre>-Wl,-u,vfscanf -lscanf_flt -lm</pre>
<p>A third version is available for environments that are tight on space. In addition to the restrictions of the standard one, this version implements no %[ specification. This version is provided in the library libscanf_min.a, and can be requested using the following options in the link stage:</p>

<pre>-Wl,-u,vfscanf -lscanf_min -lm</pre> <h3>int vfscanf_P (<b>FILE</b> * __stream, const char * __fmt, va_list __ap) [extern]</h3>
<p>Variant of <b>vfscanf()</b> using a fmt string in program memory.</p> <h3>int vprintf (const char * __fmt, va_list __ap) [extern]</h3>
<p>The function vprintf performs formatted output to stream stdout, taking a variable argument list as in <b>vfprintf()</b>.</p>

<p>See <b>vfprintf()</b> for details.</p> <h3>int vscanf (const char * __fmt, va_list __ap) [extern]</h3>
<p>The function vscanf performs formatted input from stream stdin, taking a variable argument list as in <b>vfscanf()</b>.</p>

<p>See <b>vfscanf()</b> for details.</p> <h3>int vsnprintf (char * __s, size_t __n, const char * __fmt, va_list ap) [extern]</h3>
<p>Like <b>vsprintf()</b><b>, but instead of assuming </b>s<b> to be of infinite size, no more than </b>n<b> characters (including the trailing NUL character) will be converted to </b>s<b>.</b></p>

<p>Returns the number of characters that would have been written to s if there were enough space.</p> <h3>int vsnprintf_P (char * __s, size_t __n, const char * __fmt, va_list ap) [extern]</h3>
<p>Variant of <b>vsnprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h3>int vsprintf (char * __s, const char * __fmt, va_list ap) [extern]</h3>
<p>Like <b>sprintf()</b><b> but takes a variable argument list for the arguments.</b></p> <h3>int vsprintf_P (char * __s, const char * __fmt, va_list ap) [extern]</h3>
<p>Variant of <b>vsprintf()</b><b> that uses a </b>fmt<b> string that resides in program memory.</b></p> <h2>Author</h2>
<p>Generated automatically by Doxygen for AVR-LibC from the source code.</p>
