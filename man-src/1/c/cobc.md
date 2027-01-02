---
title: "cobc(1)"
name: "cobc"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cobc/"
description: "cobc – GnuCOBOL compiler"
---

<p>cobc – GnuCOBOL compiler</p> <h2>SYNOPSIS</h2>
<pre><code>cobc [options]... file...</code></pre><h2>DESCRIPTION</h2>
<p>GnuCOBOL compiler for most COBOL dialects with lots of extensions</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>-help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>-version</b></dt> 
<dd>display compiler version and exit</dd> 
<dt><b>-i</b>, <b>-info</b></dt> 
<dd>display compiler information (build/environment) and exit</dd> 
<dt><b>-v</b>, <b>-verbose</b></dt> 
<dd>display compiler version and the commands invoked by the compiler</dd> 
<dt><b>-vv</b>, <b>-verbose</b>=<i>2</i></dt> 
<dd>like <b>-v</b> but additional pass verbose option to assembler/compiler</dd> 
<dt><b>-vvv</b>, <b>-verbose</b>=<i>3</i></dt> 
<dd>like <b>-vv</b> but additional pass verbose option to linker</dd> 
<dt><b>-q</b>, <b>-brief</b></dt> 
<dd>reduced displays, commands invoked not shown</dd> 
<dt>-###</dt> 
<dd>like <b>-v</b> but commands not executed</dd> 
<dt><b>-x</b></dt> 
<dd>build an executable program</dd> 
<dt><b>-m</b></dt> 
<dd>build a dynamically loadable module (default)</dd> 
<dt><b>-j</b> [&lt;args&gt;], <b>-job[=</b>&lt;args&gt;]</dt> 
<dd>run program after build, passing &lt;args&gt;</dd> 
<dt><b>-std=</b>&lt;dialect&gt;</dt> 
<dd>warnings/features for a specific dialect &lt;dialect&gt; can be one of: default, cobol2014, cobol2002, cobol85, xopen, ibm-strict, ibm, mvs-strict, mvs, mf-strict, mf, bs2000-strict, bs2000, acu-strict, acu, rm-strict, rm; see configuration files in directory config</dd> 
<dt><b>-F</b>, <b>-free</b></dt> 
<dd>use free source format</dd> 
<dt><b>-fixed</b></dt> 
<dd>use fixed source format (default)</dd> 
<dt><b>-O</b>, <b>-O2</b>, <b>-O3</b>, <b>-Os</b></dt> 
<dd>enable optimization</dd> 
<dt><b>-O0</b></dt> 
<dd>disable optimization</dd> 
<dt><b>-g</b></dt> 
<dd>enable C compiler debug / stack check / trace</dd> 
<dt><b>-d</b>, <b>-debug</b></dt> 
<dd>enable all run-time error checking</dd> 
<dt><b>-o</b> &lt;file&gt;</dt> 
<dd>place the output into &lt;file&gt;</dd> 
<dt><b>-b</b></dt> 
<dd>combine all input files into a single dynamically loadable module</dd> 
<dt><b>-E</b></dt> 
<dd>preprocess only; do not compile or link</dd> 
<dt><b>-C</b></dt> 
<dd>translation only; convert COBOL to C</dd> 
<dt><b>-S</b></dt> 
<dd>compile only; output assembly file</dd> 
<dt><b>-c</b></dt> 
<dd>compile and assemble, but do not link</dd> 
<dt><b>-T</b> &lt;file&gt;</dt> 
<dd>generate and place a wide program listing into &lt;file&gt;</dd> 
<dt><b>-t</b> &lt;file&gt;</dt> 
<dd>generate and place a program listing into &lt;file&gt;</dd> 
<dt><b>--tlines=</b>&lt;lines&gt;</dt> 
<dd>specify lines per page in listing, default = 55</dd> 
<dt><b>-P[=</b>&lt;dir or file&gt;]</dt> 
<dd>generate preprocessed program listing (.lst)</dd> 
<dt><b>-Xref</b></dt> 
<dd>generate cross reference through 'cobxref' (V. Coen's 'cobxref' must be in path)</dd> 
<dt><b>-I</b> &lt;directory&gt;</dt> 
<dd>add &lt;directory&gt; to copy/include search path</dd> 
<dt><b>-L</b> &lt;directory&gt;</dt> 
<dd>add &lt;directory&gt; to library search path</dd> 
<dt><b>-l</b> &lt;lib&gt;</dt> 
<dd>link the library &lt;lib&gt;</dd> 
<dt><b>-A</b> &lt;options&gt;</dt> 
<dd>add &lt;options&gt; to the C compile phase</dd> 
<dt><b>-Q</b> &lt;options&gt;</dt> 
<dd>add &lt;options&gt; to the C link phase</dd> 
<dt><b>-D</b> &lt;define&gt;</dt> 
<dd>define &lt;define&gt; for COBOL compilation</dd> 
<dt><b>-K</b> &lt;entry&gt;</dt> 
<dd>generate CALL to &lt;entry&gt; as static</dd> 
<dt><b>-conf=</b>&lt;file&gt;</dt> 
<dd>user-defined dialect configuration; see <b>-std</b></dd> 
<dt><b>-list-reserved</b></dt> 
<dd>display reserved words</dd> 
<dt><b>-list-intrinsics</b></dt> 
<dd>display intrinsic functions</dd> 
<dt><b>-list-mnemonics</b></dt> 
<dd>display mnemonic names</dd> 
<dt><b>-list-system</b></dt> 
<dd>display system routines</dd> 
<dt><b>-save-temps[=</b>&lt;dir&gt;]</dt> 
<dd>save intermediate files * default: current directory</dd> 
<dt><b>-ext</b> &lt;extension&gt;</dt> 
<dd>add file extension for resolving COPY</dd>
</dl> <h3>Warning options:</h3>
<dl> 
<dt><b>-W</b></dt> 
<dd>enable all warnings</dd> 
<dt><b>-Wall</b></dt> 
<dd>enable most warnings (all except as noted below)</dd> 
<dt><b>-Wno-</b>&lt;warning&gt;</dt> 
<dd>disable warning enabled by default, <b>-W</b> or <b>-Wall</b></dd> 
<dt><b>-Wextra</b></dt> 
<dd>additional warnings only raised with <b>-W</b> or <b>-Wall</b></dd> 
<dt><b>-Wno-unfinished</b></dt> 
<dd>do not warn if unfinished features are used * ALWAYS active</dd> 
<dt><b>-Wno-pending</b></dt> 
<dd>do not warn if pending features are mentioned * ALWAYS active</dd> 
<dt><b>-Wobsolete</b></dt> 
<dd>warn if obsolete features are used</dd> 
<dt><b>-Warchaic</b></dt> 
<dd>warn if archaic features are used</dd> 
<dt><b>-Wredefinition</b></dt> 
<dd>warn about incompatible redefinition of data items</dd> 
<dt><b>-Wtruncate</b></dt> 
<dd>warn about field truncation from constant assignments</dd> 
<dt><b>-Wpossible-truncate</b></dt> 
<dd>warn about possible field truncation * NOT set with <b>-Wall</b></dd> 
<dt><b>-Woverlap</b></dt> 
<dd>warn about overlapping MOVE of items</dd> 
<dt><b>-Wpossible-overlap</b></dt> 
<dd>warn about MOVE of items that may overlap depending on variables * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wparentheses</b></dt> 
<dd>warn about lack of parentheses around AND within OR</dd> 
<dt><b>-Wstrict-typing</b></dt> 
<dd>warn strictly about type mismatch</dd> 
<dt><b>-Wimplicit-define</b></dt> 
<dd>warn about implicitly defined data items</dd> 
<dt><b>-Wcorresponding</b></dt> 
<dd>warn about CORRESPONDING with no matching items</dd> 
<dt><b>-Winitial-value</b></dt> 
<dd>warn if initial VALUE clause is ignored</dd> 
<dt><b>-Wprototypes</b></dt> 
<dd>warn about missing FUNCTION prototypes/definitions</dd> 
<dt><b>-Warithmetic-osvs</b></dt> 
<dd>warn if arithmetic expression precision has changed</dd> 
<dt><b>-Wcall-params</b></dt> 
<dd>warn about non 01/77 items for CALL parameters * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wconstant-expression</b></dt> 
<dd>warn about expressions that always resolve to true/false</dd> 
<dt><b>-Wcolumn-overflow</b></dt> 
<dd>warn about text after program-text area, FIXED format * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wterminator</b></dt> 
<dd>warn about lack of scope terminator END-XXX * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wlinkage</b></dt> 
<dd>warn about dangling LINKAGE items * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wunreachable</b></dt> 
<dd>warn about likely unreachable statements * NOT set with <b>-Wall</b></dd> 
<dt><b>-Wno-dialect</b></dt> 
<dd>do not warn about dialect specific issues * ALWAYS active</dd> 
<dt><b>-Wothers</b></dt> 
<dd>do not warn about different issues * ALWAYS active</dd> 
<dt><b>-Wno-unsupported</b></dt> 
<dd>do not warn if runtime does not support a feature used * NOT set with <b>-Wall</b></dd> 
<dt><b>-Werror</b></dt> 
<dd>treat all warnings as errors</dd> 
<dt><b>-Werror=</b>&lt;warning&gt;</dt> 
<dd>treat specified &lt;warning&gt; as error</dd>
</dl> <h3>Compiler options:</h3>
<dl> 
<dt><b>-fsign</b>=<i>[ASCII</i>|EBCDIC] define display sign representation</dt> 
<dd>* default: machine native</dd> 
<dt><b>-ffold-copy</b>=<i>[UPPER</i>|LOWER]</dt> 
<dd>fold COPY subject to value * default: no transformation</dd> 
<dt><b>-ffold-call</b>=<i>[UPPER</i>|LOWER]</dt> 
<dd>fold PROGRAM-ID, CALL, CANCEL subject to value * default: no transformation</dd> 
<dt><b>-fdefaultbyte=</b>&lt;value&gt; initialize fields without VALUE to value</dt> 
<dd>* decimal 0..255 or any quoted character * default: initialize to picture</dd> 
<dt><b>-fmax-errors=</b>&lt;number&gt; maximum number of errors to report before</dt> 
<dd>compilation is aborted * default: 128</dd> 
<dt><b>-fintrinsics</b>=<i>[ALL</i>|intrinsic function name(,name,...)]</dt> 
<dd>intrinsics to be used without FUNCTION keyword</dd> 
<dt><b>-fdump=</b>&lt;scope&gt;</dt> 
<dd>dump data fields on abort, &lt;scope&gt; may be a combination of: ALL, WS, LS, RD, FD, SC</dd> 
<dt><b>-fcallfh=</b>&lt;function&gt;</dt> 
<dd>use external provided EXTFH interface module &lt;function&gt; for I/O</dd> 
<dt><b>-fsqldb=</b>&lt;dbtype&gt;</dt> 
<dd>which Database is used, &lt;dbtype&gt; may be MySQL, MSSQL, Oracle10, Oracle11, Oracle12</dd> 
<dt><b>-fsqlschema=</b>&lt;name&gt;</dt> 
<dd>define database schema name</dd> 
<dt><b>-fno-recursive-check</b></dt> 
<dd>disable check of recursive program call; effectively compiling as RECURSIVE program</dd> 
<dt><b>-fno-remove-unreachable</b></dt> 
<dd>disable remove of unreachable code * turned off by <b>-g</b></dd> 
<dt><b>-finline-intrinsic</b></dt> 
<dd>when possible resolve intrinsic FUNCTIONs at compile time</dd> 
<dt><b>-ftrace</b></dt> 
<dd>generate trace code * scope: executed SECTION/PARAGRAPH</dd> 
<dt><b>-ftraceall</b></dt> 
<dd>generate trace code * scope: executed SECTION/PARAGRAPH/STATEMENTS * turned on by <b>-debug</b></dd> 
<dt><b>-fsyntax-only</b></dt> 
<dd>syntax error checking only; don't emit any output</dd> 
<dt><b>-fdebugging-line</b></dt> 
<dd>enable debugging lines * 'D' in indicator column or floating &gt;&gt;D</dd> 
<dt><b>-fsource-location</b></dt> 
<dd>generate source location code * turned on by <b>-debug</b>/-g/-ftraceall</dd> 
<dt><b>-fimplicit-init</b></dt> 
<dd>automatic initialization of the COBOL runtime system</dd> 
<dt><b>-fstack-check</b></dt> 
<dd>PERFORM stack checking * turned on by <b>-debug</b> or <b>-g</b></dd> 
<dt><b>-fwrite-after</b></dt> 
<dd>use AFTER 1 for WRITE of LINE SEQUENTIAL * default: BEFORE 1</dd> 
<dt><b>-fmfcomment</b></dt> 
<dd>'*' or '/' in column 1 treated as comment * FIXED format only</dd> 
<dt><b>-facucomment</b></dt> 
<dd>'$' in indicator area treated as '*', '|' treated as floating comment</dd> 
<dt><b>-fnotrunc</b></dt> 
<dd>allow numeric field overflow * non-ANSI behaviour</dd> 
<dt><b>-fodoslide</b></dt> 
<dd>adjust items following OCCURS DEPENDING * implies <b>-fcomplex-odo</b></dd> 
<dt><b>-fsingle-quote</b></dt> 
<dd>use a single quote (apostrophe) for QUOTE * default: double quote</dd> 
<dt><b>-foptional-file</b></dt> 
<dd>treat all files as OPTIONAL * unless NOT OPTIONAL specified</dd> 
<dt><b>-fstatic-call</b></dt> 
<dd>output static function calls for the CALL statement</dd> 
<dt><b>-fno-gen-c-decl-static-call</b></dt> 
<dd>disable generation of C function declations for subroutines with static CALL</dd> 
<dt><b>-fmf-files</b></dt> 
<dd>Sequential &amp; Relative files will match Micro Focus format</dd> 
<dt><b>-fno-theaders</b></dt> 
<dd>suppress all headers and output of compilation options from listing while keeping page breaks</dd> 
<dt><b>-fno-tsource</b></dt> 
<dd>suppress source from listing</dd> 
<dt><b>-fno-tmessages</b></dt> 
<dd>suppress warning and error summary from listing</dd> 
<dt><b>-ftsymbols</b></dt> 
<dd>specify symbols in listing</dd> 
<dt><b>-fibmcomp</b></dt> 
<dd>sets <b>-fbinary-size</b>=<i>2-4-8</i> <b>-fsynchronized-clause</b>=<i>ok</i></dd> 
<dt><b>-fno-ibmcomp</b></dt> 
<dd>sets <b>-fbinary-size</b>=<i>1--8</i> <b>-fsynchronized-clause</b>=<i>ignore</i></dd>
</dl> <h3>Compiler dialect configuration options:</h3>
<dl> 
<dt><b>-freserved-words=</b>&lt;value&gt;</dt> 
<dd>use of complete/fixed reserved words</dd> 
<dt><b>-ftab-width</b>=<i>1</i>..12</dt> 
<dd>set number of spaces that are assumed for tabs</dd> 
<dt><b>-ftext-column</b>=<i>72</i>..255</dt> 
<dd>set right margin for source (fixed format only)</dd> 
<dt><b>-fpic-length=</b>&lt;number&gt;</dt> 
<dd>maximum number of characters allowed in the PICTURE character-string</dd> 
<dt><b>-fword-length</b>=<i>1</i>..63</dt> 
<dd>maximum word-length for COBOL (= programmer defined) words</dd> 
<dt><b>-fliteral-length=</b>&lt;number&gt;</dt> 
<dd>maximum literal size in general</dd> 
<dt><b>-fnumeric-literal-length</b>=<i>1</i>..38</dt> 
<dd>maximum numeric literal size</dd> 
<dt><b>-falign-record</b>=<i>0</i>..256</dt> 
<dd>align WORKING-STORAGE/LOCAL-STORAGE record on boundary</dd> 
<dt><b>-falign-opt</b></dt> 
<dd>align like MF OPT, Default: false (Like MF ALIGN=FIXED)</dd> 
<dt><b>-fbinary-size=</b>&lt;value&gt;</dt> 
<dd>binary byte size - defines the allocated bytes according to PIC, may be one of: 2-4-8, 1-2-4-8, 1--8</dd> 
<dt><b>-fbinary-byteorder=</b>&lt;value&gt;</dt> 
<dd>binary byte order, may be one of: native, big-endian</dd> 
<dt><b>-fassign-clause=</b>&lt;value&gt;</dt> 
<dd>how to interpret 'ASSIGN word': as 'ASSIGN EXTERNAL word' or 'ASSIGN DYNAMIC word'</dd> 
<dt><b>-fscreen-section-rules=</b>&lt;value&gt;</dt> 
<dd>which compiler's rules to apply to SCREEN SECTION item clauses</dd> 
<dt><b>-ffilename-mapping</b></dt> 
<dd>resolve file names at run time using environment variables.</dd> 
<dt><b>-fpretty-display</b></dt> 
<dd>alternate formatting of numeric fields</dd> 
<dt><b>-fbinary-truncate</b></dt> 
<dd>numeric truncation according to ANSI</dd> 
<dt><b>-fcomplex-odo</b></dt> 
<dd>allow complex OCCURS DEPENDING ON</dd> 
<dt><b>-findirect-redefines</b></dt> 
<dd>allow REDEFINES to other than last equal level number</dd> 
<dt><b>-flarger-redefines-ok</b></dt> 
<dd>allow larger REDEFINES items</dd> 
<dt><b>-frelax-syntax-checks</b></dt> 
<dd>allow certain syntax variations (e.g. REDEFINES position)</dd> 
<dt><b>-frelax-level-hierarchy</b></dt> 
<dd>allow non-matching level numbers</dd> 
<dt><b>-fsticky-linkage</b></dt> 
<dd>LINKAGE-SECTION items remain allocated between invocations</dd> 
<dt><b>-fmove-ibm</b></dt> 
<dd>MOVE operates as on IBM (left to right, byte by byte), otherwise no propagating move</dd> 
<dt><b>-fperform-osvs</b></dt> 
<dd>exit point of any currently executing perform is recognized if reached</dd> 
<dt><b>-farithmetic-osvs</b></dt> 
<dd>limit precision in intermediate results to precision of final result (less accurate)</dd> 
<dt><b>-fconstant-folding</b></dt> 
<dd>evaluate constant expressions at compile time</dd> 
<dt><b>-fhostsign</b></dt> 
<dd>allow hexadecimal value 'F' for NUMERIC test of signed PACKED DECIMAL field</dd> 
<dt><b>-fprogram-name-redefinition</b></dt> 
<dd>program names don't lead to a reserved identifier</dd> 
<dt><b>-faccept-update</b></dt> 
<dd>set WITH UPDATE clause as default for ACCEPT dest-item, instead of WITH NO UPDATE</dd> 
<dt><b>-faccept-auto</b></dt> 
<dd>set WITH AUTO clause as default for ACCEPT dest-item, instead of WITH TAB</dd> 
<dt><b>-fconsole-is-crt</b></dt> 
<dd>assume CONSOLE IS CRT if not set otherwise</dd> 
<dt><b>-fno-echo-means-secure</b></dt> 
<dd>NO-ECHO hides input with asterisks like SECURE</dd> 
<dt><b>-fline-col-zero-default</b></dt> 
<dd>assume a field DISPLAY starts at LINE 0 COL 0 (i.e. at the cursor), not LINE 1 COL 1</dd> 
<dt><b>-freport-column-plus</b></dt> 
<dd>in a REPORT COLUMN may have PLUS num, + num, or +num</dd> 
<dt><b>-fdisplay-special-fig-consts</b></dt> 
<dd>special behaviour of DISPLAY SPACE/ALL X'01'/ALL X'02'/ALL X'07'</dd> 
<dt><b>-fbinary-comp-1</b></dt> 
<dd>COMP-1 is a 16-bit signed integer</dd> 
<dt><b>-fmove-non-numeric-lit-to-numeric-is-zero</b></dt> 
<dd>imply zero in move of non-numeric literal to numeric items</dd>
</dl>
<p><b>-fimplicit-assign-dynamic-var</b> implicitly define a variable if an ASSIGN DYNAMIC does not match any data item</p>
<dl> 
<dt><b>-fcomment-paragraphs=</b>&lt;support&gt;</dt> 
<dd>comment paragraphs in IDENTIFICATION DIVISION (AUTHOR, DATE-WRITTEN, ...)</dd> 
<dt><b>-fmemory-size-clause=</b>&lt;support&gt;</dt> 
<dd>MEMORY-SIZE clause</dd>
</dl>
<p><b>-fmultiple-file-tape-clause=</b>&lt;support&gt; MULTIPLE-FILE-TAPE clause</p>
<dl> 
<dt><b>-flabel-records-clause=</b>&lt;support&gt;</dt> 
<dd>LABEL-RECORDS clause</dd> 
<dt><b>-fvalue-of-clause=</b>&lt;support&gt;</dt> 
<dd>VALUE-OF clause</dd> 
<dt><b>-fdata-records-clause=</b>&lt;support&gt;</dt> 
<dd>DATA-RECORDS clause</dd> 
<dt><b>-ftop-level-occurs-clause=</b>&lt;support&gt;</dt> 
<dd>OCCURS clause on top-level</dd> 
<dt><b>-fsame-as-clause=</b>&lt;support&gt;</dt> 
<dd>SAME AS clause</dd> 
<dt><b>-fsynchronized-clause=</b>&lt;support&gt;</dt> 
<dd>SYNCHRONIZED clause</dd> 
<dt><b>-fsync-left-right=</b>&lt;support&gt;</dt> 
<dd>LEFT/RIGHT phrases in SYNCHRONIZED clause</dd> 
<dt><b>-fspecial-names-clause=</b>&lt;support&gt;</dt> 
<dd>SPECIAL-NAMES clause</dd> 
<dt><b>-fgoto-statement-without-name=</b>&lt;support&gt;</dt> 
<dd>GOTO statement without name</dd> 
<dt><b>-fstop-literal-statement=</b>&lt;support&gt;</dt> 
<dd>STOP-literal statement</dd>
</dl>
<p><b>-fstop-identifier-statement=</b>&lt;support&gt; STOP-identifier statement</p>
<dl> 
<dt><b>-fdebugging-mode=</b>&lt;support&gt;</dt> 
<dd>DEBUGGING MODE and debugging indicator</dd>
</dl>
<p><b>-fuse-for-debugging=</b>&lt;support&gt; USE FOR DEBUGGING</p>
<dl> 
<dt><b>-fpadding-character-clause=</b>&lt;support&gt;</dt> 
<dd>PADDING CHARACTER clause</dd> 
<dt><b>-fnext-sentence-phrase=</b>&lt;support&gt;</dt> 
<dd>NEXT SENTENCE phrase</dd> 
<dt><b>-flisting-statements=</b>&lt;support&gt;</dt> 
<dd>listing-directive statements EJECT, SKIP1, SKIP2, SKIP3</dd> 
<dt><b>-ftitle-statement=</b>&lt;support&gt;</dt> 
<dd>listing-directive statement TITLE</dd> 
<dt><b>-fentry-statement=</b>&lt;support&gt;</dt> 
<dd>ENTRY statement</dd> 
<dt><b>-fmove-noninteger-to-alphanumeric=</b>&lt;support&gt;</dt> 
<dd>move noninteger to alphanumeric</dd>
</dl>
<p><b>-foccurs-max-length-without-subscript</b> occurs max length without subscript</p>
<dl> 
<dt><b>-flength-in-data-division</b></dt> 
<dd>length in data division</dd> 
<dt><b>-fmove-figurative-constant-to-numeric=</b>&lt;support&gt;</dt> 
<dd>move figurative constants to numeric</dd> 
<dt><b>-fmove-figurative-space-to-numeric=</b>&lt;support&gt;</dt> 
<dd>move figurative constant SPACE to numeric</dd> 
<dt><b>-fmove-figurative-quote-to-numeric=</b>&lt;support&gt;</dt> 
<dd>move figurative constant QUOTE to numeric</dd> 
<dt><b>-fodo-without-to=</b>&lt;support&gt;</dt> 
<dd>OCCURS DEPENDING ON without to</dd> 
<dt><b>-fsection-segments=</b>&lt;support&gt;</dt> 
<dd>section segments</dd> 
<dt><b>-falter-statement=</b>&lt;support&gt;</dt> 
<dd>ALTER statement</dd> 
<dt><b>-fcall-overflow=</b>&lt;support&gt;</dt> 
<dd>OVERFLOW clause for CALL</dd> 
<dt><b>-fnumeric-boolean=</b>&lt;support&gt;</dt> 
<dd>boolean literals (B'1010')</dd> 
<dt><b>-fhexadecimal-boolean=</b>&lt;support&gt;</dt> 
<dd>hexadecimal-boolean literals (BX'A')</dd>
</dl>
<p><b>-fnational-literals=</b>&lt;support&gt; national literals (N'UTF-16 string')</p>
<dl> 
<dt><b>-fhexadecimal-national-literals=</b>&lt;support&gt;</dt> 
<dd>hexadecimal-national literals (NX'265E')</dd> 
<dt><b>-fnational-character-literals=</b>&lt;support&gt;</dt> 
<dd>non-standard national literals (NC'UTF-16 string')</dd>
</dl>
<p><b>-fhp-octal-literals=</b>&lt;support&gt; HP COBOL octal literals (%377)</p>
<dl> 
<dt><b>-facu-literals=</b>&lt;support&gt;</dt> 
<dd>ACUCOBOL-GT literals (#B #O #H #X)</dd>
</dl>
<p><b>-fword-continuation=</b>&lt;support&gt; continuation of COBOL words</p>
<dl> 
<dt><b>-fnot-exception-before-exception=</b>&lt;support&gt;</dt> 
<dd>NOT ON EXCEPTION before ON EXCEPTION</dd>
</dl>
<p><b>-faccept-display-extensions=</b>&lt;support&gt; extensions to ACCEPT and DISPLAY</p>
<dl> 
<dt><b>-frenames-uncommon-levels=</b>&lt;support&gt;</dt> 
<dd>RENAMES of 01-, 66- and 77-level items</dd>
</dl>
<p><b>-fsymbolic-constant=</b>&lt;support&gt; constants defined in SPECIAL-NAMES</p>
<dl> 
<dt><b>-fconstant-78=</b>&lt;support&gt;</dt> 
<dd>constant with level 78 item (note: has left to right precedence in expressions)</dd> 
<dt><b>-fconstant-01=</b>&lt;support&gt;</dt> 
<dd>constant with level 01 CONSTANT AS/FROM item</dd> 
<dt><b>-fperform-varying-without-by=</b>&lt;support&gt;</dt> 
<dd>PERFORM VARYING without BY phrase (implies BY 1)</dd> 
<dt><b>-freference-out-of-declaratives=</b>&lt;support&gt;</dt> 
<dd>references to sections not in DECLARATIVES from within DECLARATIVES</dd> 
<dt><b>-freference-bounds-check=</b>&lt;support&gt;</dt> 
<dd>reference modification strict bounds check</dd> 
<dt><b>-fprogram-prototypes=</b>&lt;support&gt;</dt> 
<dd>CALL/CANCEL with program-prototype-name</dd> 
<dt><b>-fcall-convention-mnemonic=</b>&lt;support&gt;</dt> 
<dd>specifying call-convention by mnemonic</dd> 
<dt><b>-fcall-convention-linkage=</b>&lt;support&gt;</dt> 
<dd>specifying call-convention by WITH ... LINKAGE</dd> 
<dt><b>-fnumeric-value-for-edited-item=</b>&lt;support&gt;</dt> 
<dd>numeric literals in VALUE clause of numeric-edited items</dd> 
<dt><b>-fincorrect-conf-sec-order=</b>&lt;support&gt;</dt> 
<dd>incorrect order of CONFIGURATION SECTION paragraphs</dd>
</dl>
<p><b>-fdefine-constant-directive=</b>&lt;support&gt; allow &gt;&gt; DEFINE CONSTANT var AS literal</p>
<dl> 
<dt><b>-ffree-redefines-position=</b>&lt;support&gt;</dt> 
<dd>REDEFINES clause not following entry-name in definition</dd> 
<dt><b>-frecords-mismatch-record-clause=</b>&lt;support&gt;</dt> 
<dd>record sizes does not match RECORD clause</dd> 
<dt><b>-frecord-delimiter=</b>&lt;support&gt;</dt> 
<dd>RECORD DELIMITER clause</dd> 
<dt><b>-fsequential-delimiters=</b>&lt;support&gt;</dt> 
<dd>BINARY-SEQUENTIAL and LINE-SEQUENTIAL phrases in RECORD DELIMITER</dd> 
<dt><b>-frecord-delim-with-fixed-recs=</b>&lt;support&gt;</dt> 
<dd>RECORD DELIMITER clause on file with fixed-length records</dd>
</dl>
<p><b>-fmissing-statement=</b>&lt;support&gt; missing statement (e.g. empty IF / PERFORM)</p>
<dl> 
<dt><b>-fzero-length-literals=</b>&lt;support&gt;</dt> 
<dd>zero-length literals, e.g. '' and &quot;&quot;</dd> 
<dt><b>-fxml-generate-extra-phrases=</b>&lt;support&gt;</dt> 
<dd>XML GENERATE's phrases other than COUNT IN</dd> 
<dt><b>-fcontinue-after=</b>&lt;support&gt;</dt> 
<dd>AFTER phrase in CONTINUE statement</dd> 
<dt><b>-fgoto-entry=</b>&lt;support&gt;</dt> 
<dd>ENTRY FOR GOTO and GOTO ENTRY statements</dd> 
<dt><b>-fdepending-on-not-fixed=</b>&lt;support&gt;</dt> 
<dd>depending-on-not-fixed</dd> 
<dt><b>-fbinary-sync-clause=</b>&lt;support&gt;</dt> 
<dd>BINARY-SHORT/LONG/DOUBLE SYNCHRONIZED clause</dd> 
<dt><b>-fnonnumeric-with-numeric-group-usage=</b>&lt;support&gt;</dt> 
<dd>Non-numeric item with numeric group USAGE clause</dd> 
<dt><b>-fassign-variable=</b>&lt;support&gt;</dt> 
<dd>ASSIGN [TO] variable in SELECT</dd> 
<dt><b>-fassign-using-variable=</b>&lt;support&gt;</dt> 
<dd>ASSIGN USING/VARYING variable in SELECT</dd> 
<dt><b>-fassign-ext-dyn=</b>&lt;support&gt;</dt> 
<dd>ASSIGN EXTERNAL/DYNAMIC in SELECT</dd> 
<dt><b>-fassign-disk-from=</b>&lt;support&gt;</dt> 
<dd>ASSIGN DISK FROM variable in SELECT</dd>
<dd>where &lt;support&gt; is one of the following: 'ok', 'warning', 'archaic', 'obsolete', 'skip', 'ignore', 'error', 'unconformable'</dd></dl>
<dl> 
<dt><b>-fnot-reserved=</b>&lt;word&gt;</dt> 
<dd>word to be taken out of the reserved words list</dd> 
<dt><b>-freserved=</b>&lt;word&gt;</dt> 
<dd>word to be added to reserved words list</dd> 
<dt><b>-freserved=</b>&lt;word&gt;:&lt;alias&gt;</dt> 
<dd>word to be added to reserved words list as alias</dd> 
<dt><b>-fnot-register=</b>&lt;word&gt;</dt> 
<dd>special register to disable</dd> 
<dt><b>-fregister=</b>&lt;word&gt;</dt> 
<dd>special register to enable</dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Keisuke Nishida, Roger While, Ron Norman, Simon Sobisch, Edward Hart Built Feb 06 2026 20:18:44 Packaged Jun 06 2020 20:56:36 UTC C version &quot;15.2.0&quot;</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: bug-gnucobol@gnu.org or (preferably) use the issue tracker via the home page. <br/> GnuCOBOL home page: &lt;https://www.gnu.org/software/gnucobol/&gt; <br/> General help using GNU software: &lt;https://www.gnu.org/gethelp/&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2020 Free Software Foundation, Inc. License GPLv3+: GNU GPL version 3 or later &lt;https://gnu.org/licenses/gpl.html&gt; <br/> This is free software; see the source for copying conditions. There is NO warranty; not even for MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.</p> <h2>SEE ALSO</h2>
<p>The full documentation for <b>cobc</b> is maintained as a Texinfo manual. If the <b>info</b> and <b>cobc</b> programs are properly installed at your site, the command</p>
<dl> 
 
<dd><b>info gnucobol</b></dd>
</dl>
<p>should give you access to the complete manual.</p>
