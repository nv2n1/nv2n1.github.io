---

title: "iasl(1)"
name: "iasl"
section: "1"
letter: "i"
url: "/docs/linux/man/1-iasl/"
description: "iasl – ACPI Source Language compiler/decompiler"
---

<p>iasl – ACPI Source Language compiler/decompiler</p> <h2>SYNOPSIS</h2>
<pre><code>iasl [&lt;option&gt;...] &lt;input-file&gt; ...</code></pre><h2>DESCRIPTION</h2>
<p>This manual page briefly documents the <b>iasl</b> command. The option list is taken from the iasl interactive help.</p>
<p><b>iasl</b> is an ASL compiler and decompiler. This command provides both the ability to translate one or more ASL source files to their corresponding AML binary files, and the ability to translate AML binary files back to readable ASL source.</p>
<p>Much more detailed documentation may be found at http://www.acpica.org/documentation/.</p>
 <h2>OPTIONS</h2> <h3>Global</h3>
<dl> 
<dt><b>-@ &lt;file&gt;</b></dt> 
<dd>Specify command file</dd> 
<dt><b>-I &lt;dir&gt;</b></dt> 
<dd>Specify additional include directory</dd> 
<dt><b>-T &lt;sig&gt;|ALL|*</b></dt> 
<dd>Create table template file for ACPI &lt;sig&gt;</dd> 
<dt><b>-v</b></dt> 
<dd>Display compiler version  </dd>
</dl> <h3>Preprocessor</h3>
<dl> 
<dt><b>-D &lt;symbol&gt;</b></dt> 
<dd>Define sybol for preprocessor use</dd> 
<dt><b>-li</b></dt> 
<dd>Create prepocessed output file (*.i)</dd> 
<dt><b>-P</b></dt> 
<dd>Preprocess only and create preprocessor output file (*.i)</dd> 
<dt><b>-Pn</b></dt> 
<dd>Disable preprocessor  </dd>
</dl> <h3>General Output</h3>
<dl> 
<dt><b>-p &lt;prefix&gt;</b></dt> 
<dd>Specify path/filename prefix for all output files</dd> 
<dt><b>-va</b></dt> 
<dd>Disable all errors and warnings (summary only)</dd> 
<dt><b>-vi</b></dt> 
<dd>Less verbose errors and warnings for use with IDEs</dd> 
<dt><b>-vo</b></dt> 
<dd>Enable optimization comments</dd> 
<dt><b>-vr</b></dt> 
<dd>Disable remarks</dd> 
<dt><b>-vs</b></dt> 
<dd>Disable signon</dd> 
<dt><b>-w{1|2|3}</b></dt> 
<dd>Set warning reporting level</dd> 
<dt><b>-we</b></dt> 
<dd>Report warnings as errors  </dd>
</dl> <h3>AML and Data Output Files</h3>
<dl> 
<dt><b>-s{a|c}</b></dt> 
<dd>Create assembler or C source file (*.asm or *.c)</dd> 
<dt><b>-i{a|c}</b></dt> 
<dd>Create assembler or C include file (*.inc or *.h)</dd> 
<dt><b>-t{a|c|s}</b></dt> 
<dd>Create assembler, C, or ASL hex table (*.hex)  </dd>
</dl> <h3>AML Code Generation</h3>
<dl> 
<dt><b>-oa</b></dt> 
<dd>Disable all optimizations (compatibility mode)</dd> 
<dt><b>-of</b></dt> 
<dd>Disable constant folding</dd> 
<dt><b>-oi</b></dt> 
<dd>Disable integer optimization to Zero/One/Ones</dd> 
<dt><b>-on</b></dt> 
<dd>Disable named reference string optimization</dd> 
<dt><b>-cr</b></dt> 
<dd>Disable Resource Descriptor error checking</dd> 
<dt><b>-in</b></dt> 
<dd>Ignore NoOp operators</dd> 
<dt><b>-r &lt;revision&gt;</b></dt> 
<dd>Override table header Revision (1-255)  </dd>
</dl> <h3>ASL Listing Files</h3>
<dl> 
<dt><b>-l</b></dt> 
<dd>Create mixed listing file (ASL source and AML) (*.lst)</dd> 
<dt><b>-ln</b></dt> 
<dd>Create namespace file (*.nsp)</dd> 
<dt><b>-ls</b></dt> 
<dd>Create combined source file (expanded includes) (*.src)  </dd>
</dl> <h3>ACPI Data Tables</h3>
<dl> 
<dt><b>-G</b></dt> 
<dd>Compile custom table containing generic operators</dd> 
<dt><b>-vt</b></dt> 
<dd>Create verbose templates (full disassembly)  </dd>
</dl> <h3>AML Disassembler</h3>
<dl> 
<dt><b>-d [&lt;file&gt;]</b></dt> 
<dd>Disassemble AML to ASL source code file (*.dsl)</dd> 
<dt><b>-da [&lt;file1&gt;,&lt;file2&gt;]</b></dt> 
<dd>Disassemble multiple tables from single namespace</dd> 
<dt><b>-db</b></dt> 
<dd>Do not translate Buffers to Resource Templates</dd> 
<dt><b>-dc [&lt;file&gt;]</b></dt> 
<dd>Disassemble AML and immediately compile it <br/> (Obtain DSDT from current system if no input file)</dd> 
<dt><b>-e [&lt;file1&gt;,&lt;file2&gt;]</b></dt> 
<dd>Include ACPI table(s) for external symbol resolution</dd> 
<dt><b>-g</b></dt> 
<dd>Get ACPI tables and write to files (*.dat)</dd> 
<dt><b>-in</b></dt> 
<dd>Ignore NoOp opcodes</dd> 
<dt><b>-vt</b></dt> 
<dd>Dump binary table date in hex format within output file  </dd>
</dl> <h3>Help</h3>
<dl> 
<dt><b>-h</b></dt> 
<dd>Additional help and compiler debug options</dd> 
<dt><b>-hc</b></dt> 
<dd>Display operators allowed in constant expressions</dd> 
<dt><b>-hf</b></dt> 
<dd>Display help for output file name generation</dd> 
<dt><b>-hr</b></dt> 
<dd>Display ACPI reserved method names</dd> 
<dt><b>-ht</b></dt> 
<dd>Display currently supported ACPI table names  </dd>
</dl> <h3>Debug</h3>
<dl> 
<dt><b>-b{f|t}</b></dt> 
<dd>Create debug file (full or parse tree only) (*.txt)</dd> 
<dt><b>-f</b></dt> 
<dd>Ignore errors, force creation of AML output file(s)</dd> 
<dt><b>-n</b></dt> 
<dd>Parse only, no output generation</dd> 
<dt><b>-ot</b></dt> 
<dd>Display compiles times and statistics</dd> 
<dt><b>-x &lt;level&gt;</b></dt> 
<dd>Set debug level for trace output</dd> 
<dt><b>-z</b></dt> 
<dd>Do not insert new compiler ID for DataTables  </dd>
</dl> <h2>AUTHOR</h2>
<p>iasl was written by Robert Moore &lt;robert.moore@intel.com&gt;.</p>
<p>This manual page was written by Mattia Dongili &lt;malattia@debian.org&gt;, for the Debian project (but may be used by others). It was updated for the Fedora project by Al Stone &lt;ahs3@redhat.com&gt; (and may also be used by others).</p>
