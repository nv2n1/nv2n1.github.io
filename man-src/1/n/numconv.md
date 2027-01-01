---

title: "numconv(1)"
name: "numconv"
section: "1"
letter: "n"
url: "/docs/linux/man/1-numconv/"
description: "numconv – convert numbers from one number system to another"
---

<p>numconv – convert numbers from one number system to another</p> <h2>SYNOPSIS</h2>
<pre><code>Numconv &lt;options&gt;</code></pre><h2>DESCRIPTION</h2>
<p>numconv is a filter that converts integers from one number system to another. For example, it can convert from Roman Numerals such as &quot;CCLVI&quot; to ordinary Western numbers such as &quot;256&quot; or from Western numbers to Chinese. The great majority of number systems, both modern and ancient, are supported, including numerous variants.</p>
<p>If the input number system is 'all', the number system will be autodetected.</p>
<p><b>numconv</b> is a command line interface to <b>libuninum</b> a library for converting between textual representations of numbers and machine-internal representations. Further information about the conversions performed is available in the documentation for this library.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-i</b> &lt;input file&gt;</dt> 
<dd>Read input from the specified file.</dd> 
<dt><b>-o</b> &lt;output file&gt;</dt> 
<dd>Write output into the specified file.</dd> 
<dt><b>-I</b></dt> 
<dd>Identify the number system of the input.</dd> 
<dt><b>-c</b></dt> 
<dd>List the available number system cover terms.</dd> 
<dt><b>-l</b></dt> 
<dd>List the available number systems.</dd> 
<dt><b>-f</b> &lt;input number system&gt;</dt> 
<dd>Specify the number system of the input.</dd> 
<dt><b>-t</b> &lt;output number system&gt;</dt> 
<dd>Specify the number system of the output.</dd> 
<dt><b>-b</b> &lt;input base&gt;</dt> 
<dd>Specify the input base for Western numbers. The base must be in the range [1,36].</dd> 
<dt><b>-B</b> &lt;output base&gt;</dt> 
<dd>Specify the output base for Western numbers. The base must be in the range [1,36].</dd> 
<dt><b>-g</b> &lt;output general group size&gt;</dt> 
<dd>Specify the size of digit groups other than the ow-order group. The default is 3.</dd> 
<dt><b>-G</b> &lt;output low group size&gt;</dt> 
<dd>Specify the size of the low-order group of digits. The default is 3.</dd> 
<dt><b>-s</b> &lt;output group separator character&gt;</dt> 
<dd>Specify character to use as &quot;thousands separator&quot;. The default is a comma.</dd> 
<dt><b>-L</b></dt> 
<dd>Set the output grouping parameters, general group size, first group size, and group separator character, according to the current locale.</dd> 
<dt><b>-m</b></dt> 
<dd>When generating Roman numerals, use unit characters with superscript macron for thousands greater than one instead of Ms.</dd> 
<dt><b>-h</b></dt> 
<dd>Print help information.</dd> 
<dt><b>-v</b></dt> 
<dd>Print version information.</dd>
</dl> <h2>EXAMPLES</h2>
<p>To convert from Roman Numerals to ordinary Western numbers:</p>
<p>numconv -f Roman -t Western_Lower</p>
<p>To convert from ordinary Western numbers to the variety of number in current use in the People's Republic of China:</p>
<p>numconv -f Western -t Mandarin_Regular_Simplified</p>
<p>To convert from ordinary Western numbers to Western numbers in base 2:</p>
<p>numconv -f Western_Lower -t Western_Lower -B 2</p>
<p>To convert from Urdu numbers to Hindi numbers with the traditional Indian grouping:</p>
<p>numconv -f Perso_Arabic -t Devanagari -g 2</p>
 <h2>SEE ALSO</h2>
<p>libuninum (3)</p>
 <h2>AUTHOR</h2>
<p>Bill Poser (billposer@alum.mit.edu)</p> <h2>LICENSE</h2>
<p>GNU General Public License, version 2. (http://www.gnu.org/licenses/gpl.txt)</p>
