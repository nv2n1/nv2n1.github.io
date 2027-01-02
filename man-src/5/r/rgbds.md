---
title: "rgbds(5)"
name: "rgbds"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rgbds/"
description: "rgbds – object file format documentation"
---

<p><code>rgbds</code> – object file format documentation</p> <h2>DESCRIPTION</h2>
<p>This is the description of the RGB object file format that is output by rgbasm(1) and read by rgblink(1).</p> <h2>FILE STRUCTURE</h2>
<p>The following types are used:</p>
<p><code>LONG</code> is a 32-bit integer stored in little-endian format. <code>BYTE</code> is an 8-bit integer. <code>STRING</code> is a 0-terminated string of <code>BYTE</code>. Brackets after a type (e.g. <code>LONG</code>[<var>n</var>]) indicate <var>n</var> consecutive elements (here, <code>LONG</code>s). All items are contiguous, with no padding anywhere—this also means that they may not be aligned in the file!</p>
<p><code>REPT</code> <var>n</var> indicates that the fields between the <code>REPT</code> and corresponding <code>ENDR</code> are repeated <var>n</var> times.</p>
<p>All IDs refer to objects within the file; for example, symbol ID $0001 refers to the second symbol defined in <i>this</i> object file's Symbols array. The only exception is the Source file info nodes, whose IDs are backwards, i.e. source node ID $0000 refers to the <i>last</i> node in the array, not the first one. References to other object files are made by imports (symbols), by name (sections), etc.—but never by ID.</p> <h3>Header</h3>
<dl> 
<dt><code>BYTE</code> <var>Magic[4]</var></dt> 
<dd>&quot;RGB9&quot;</dd> 
<dt><code>LONG</code> <var>RevisionNumber</var></dt> 
<dd>The format's revision number this file uses. (This is always in the same place in all revisions.)</dd> 
<dt><code>LONG</code> <var>NumberOfSymbols</var></dt> 
<dd>How many symbols are defined in this object file.</dd> 
<dt><code>LONG</code> <var>NumberOfSections</var></dt> 
<dd>How many sections are defined in this object file.</dd>
</dl> <h3>Source file info</h3>
<dl> 
<dt><code>LONG</code> <var>NumberOfNodes</var></dt> 
<dd>The number of source context nodes contained in this file.</dd> 
<dt><code>REPT</code> <var>NumberOfNodes</var></dt> 
<dd> <dl> 
<dt><code>LONG</code> <var>ParentID</var></dt> 
<dd>ID of the parent node, -1 meaning that this is the root node. <p><b>Important</b>: the nodes are actually written in <b>reverse</b> order, meaning the node with ID 0 is the last one in the list!</p> </dd> 
<dt><code>LONG</code> <var>ParentLineNo</var></dt> 
<dd>Line at which the parent node's context was exited; meaningless for the root node.</dd> 
<dt><code>BYTE</code> <var>Type</var></dt> 
<dd>Bits 0–6 indicate the node's type: <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td>REPT node</td> </tr> <tr> <td>1</td> <td>File node</td> </tr> <tr> <td>2</td> <td>Macro node</td> </tr> </table> <p>Bit 7 being set means that the node is &quot;quieted&quot; (see “Excluding locations from backtraces” in rgbasm(5)).</p> </dd> 
<dt><code>IF</code> <var>Type</var> ≠ 0</dt> 
<dd>If the node is not a REPT node...  <dl> 
<dt><code>STRING</code> <var>Name</var></dt> 
<dd>The node's name: either a file name, or the macro's name prefixed by its definition's file name (e.g. ‘<code>src/includes/defines.asm::error</code>’).</dd> </dl> </dd> 
<dt><code>ELSE</code></dt> 
<dd>If the node is a REPT, it also contains the iteration counter of all parent REPTs.  <dl> 
<dt><code>LONG</code> <var>Depth</var></dt> <dd style="width: auto;"> </dd> 
<dt><code>LONG</code> <var>Iter</var>[<var>Depth</var>]</dt> 
<dd>The number of REPT iterations, by increasing depth.</dd> </dl> </dd> 
<dt><code>ENDC</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>ENDR</code></dt> <dd style="width: auto;"> </dd>
</dl> <h3>Symbols</h3>
<dl> 
<dt><code>REPT</code> <var>NumberOfSymbols</var></dt> 
<dd> <dl> 
<dt><code>STRING</code> <var>Name</var></dt> 
<dd>This symbol's name. Local symbols are stored as their full name (‘<code>Scope.symbol</code>’).</dd> 
<dt><code>BYTE</code> <var>Type</var></dt> 
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td><b>Local</b> symbol only used in this file.</td> </tr> <tr> <td>1</td> <td><b>Import</b> of an exported symbol (by name) from another object file.</td> </tr> <tr> <td>2</td> <td><b>Exported</b> symbol visible from other object files.</td> </tr> </table> </dd> 
<dt><code>IF</code> <var>Type</var> ≠ 1</dt> 
<dd>If the symbol is defined in this object file...  <dl> 
<dt><code>LONG</code> <var>NodeID</var></dt> 
<dd>Context in which the symbol was defined.</dd> 
<dt><code>LONG</code> <var>LineNo</var></dt> 
<dd>Line number in the context at which the symbol was defined.</dd> 
<dt><code>LONG</code> <var>SectionID</var></dt> 
<dd>The ID of the section in which the symbol is defined. If the symbol doesn't belong to any specific section (i.e. it's a constant), this field contains -1.</dd> 
<dt><code>LONG</code> <var>Value</var></dt> 
<dd>The symbol's value. If the symbol belongs to a section, this is the offset within that symbol's section.</dd> </dl> </dd> 
<dt><code>ENDC</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>ENDR</code></dt> <dd style="width: auto;"> </dd>
</dl> <h3>Sections</h3>
<dl> 
<dt><code>REPT</code> <var>NumberOfSections</var></dt> 
<dd> <dl> 
<dt><code>STRING</code> <var>Name</var></dt> 
<dd>The section's name.</dd> 
<dt><code>LONG</code> <var>NodeID</var></dt> 
<dd>Context in which the section was defined.</dd> 
<dt><code>LONG</code> <var>LineNo</var></dt> 
<dd>Line number in the context at which the section was defined.</dd> 
<dt><code>LONG</code> <var>Size</var></dt> 
<dd>The section's size, in bytes.</dd> 
<dt><code>BYTE</code> <var>Type</var></dt> 
<dd>Bits 0–2 indicate the section's type: <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td>WRAM0</td> </tr> <tr> <td>1</td> <td>VRAM</td> </tr> <tr> <td>2</td> <td>ROMX</td> </tr> <tr> <td>3</td> <td>ROM0</td> </tr> <tr> <td>4</td> <td>HRAM</td> </tr> <tr> <td>5</td> <td>WRAMX</td> </tr> <tr> <td>6</td> <td>SRAM</td> </tr> <tr> <td>7</td> <td>OAM</td> </tr> </table> <p>Bit 7 being set means that the section is a &quot;union&quot; (see “Unionized sections” in rgbasm(5)). Bit 6 being set means that the section is a &quot;fragment&quot; (see “Section fragments” in rgbasm(5)). These two bits are mutually exclusive.</p> </dd> 
<dt><code>LONG</code> <var>Address</var></dt> 
<dd>Address this section must be placed at. This must either be valid for the section's <var>Type</var> (as affected by flags like <code>-t</code> or <code>-d</code> in rgblink(1)), or -1 to indicate that the linker should automatically decide (the section is “floating”).</dd> 
<dt><code>LONG</code> <var>Bank</var></dt> 
<dd>ID of the bank this section must be placed in. This must either be valid for the section's <var>Type</var> (with the same caveats as for the <var>Address</var>), or -1 to indicate that the linker should automatically decide.</dd> 
<dt><code>BYTE</code> <var>Alignment</var></dt> 
<dd>How many bits of the section's address should be equal to <var>AlignOfs</var>, starting from the least-significant bit.</dd> 
<dt><code>LONG</code> <var>AlignOfs</var></dt> 
<dd>Alignment offset. Must be strictly less than ‘<code>1 &lt;&lt; <var>Alignment</var></code>’.</dd> 
<dt><code>IF</code> <var>Type</var> = 2 || <var>Type</var> = 3</dt> 
<dd>If the section has ROM type, it contains data.  <dl> 
<dt><code>BYTE</code> <var>Data</var>[Size]</dt> 
<dd>The section's raw data. Bytes that will be patched over must be present, even though their contents will be overwritten.</dd> 
<dt><code>LONG</code> <var>NumberOfPatches</var></dt> 
<dd>How many patches must be applied to this section's <var>Data</var>.</dd> 
<dt><code>REPT</code> <var>NumberOfPatches</var></dt> 
<dd> <dl> 
<dt><code>LONG</code> <var>NodeID</var></dt> 
<dd>Context in which the patch was defined.</dd> 
<dt><code>LONG</code> <var>LineNo</var></dt> 
<dd>Line number in the context at which the patch was defined.</dd> 
<dt><code>LONG</code> <var>Offset</var></dt> 
<dd>Offset within the section's <var>Data</var> at which the patch should be applied. Must not be greater than the section's <var>Size</var> minus the patch's size (see <var>Type</var> below).</dd> 
<dt><code>LONG</code> <var>PCSectionID</var></dt> 
<dd>ID of the section in which PC is located. (This is usually the same section within which the patch is applied, except for e.g. ‘<code>LOAD</code>’ blocks, see “RAM code” in rgbasm(5).)</dd> 
<dt><code>LONG</code> <var>PCOffset</var></dt> 
<dd>Offset of the PC symbol within the section designated by <var>PCSectionID</var>. It is expected that PC points to the instruction's first byte for instruction operands (i.e. ‘<code>jp @</code>’ must be an infinite loop), and to the patch's first byte otherwise (‘<code>db</code>’, ‘<code>dw</code>’, ‘<code>dl</code>’).</dd> 
<dt><code>BYTE</code> <var>Type</var></dt> 
<dd> <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td>Single-byte patch</td> </tr> <tr> <td>1</td> <td>Little-endian two-byte patch</td> </tr> <tr> <td>2</td> <td>Little-endian four-byte patch</td> </tr> <tr> <td>3</td> <td>Single-byte ‘<code>jr</code>’ patch; the patch's value will be subtracted to PC + 2 (i.e. ‘<code>jr @</code>’ must be the infinite loop ‘<code>18 FE</code>’).</td> </tr> </table> </dd> 
<dt><code>LONG</code> <var>RPNSize</var></dt> 
<dd>Size of the <var>RPNExpr</var> below.</dd> 
<dt><code>BYTE</code> <var>RPNExpr</var>[RPNSize]</dt> 
<dd>The patch's value, encoded as a RPN expression (see RPN expressions).</dd> </dl> </dd> 
<dt><code>ENDR</code></dt> <dd style="width: auto;"> </dd> </dl> </dd> 
<dt><code>ENDC</code></dt> <dd style="width: auto;"> </dd> </dl> </dd>
</dl> <h3>Assertions</h3>
<dl> 
<dt><code>LONG</code> <var>NumberOfAssertions</var></dt> 
<dd>How many assertions this object file contains.</dd> 
<dt><code>REPT</code> <var>NumberOfAssertions</var></dt> 
<dd>Assertions are essentially patches with a message.  <dl> 
<dt><code>LONG</code> <var>NodeID</var></dt> 
<dd>Context in which the assertions was defined.</dd> 
<dt><code>LONG</code> <var>LineNo</var></dt> 
<dd>Line number in the context at which the assertion was defined.</dd> 
<dt><code>LONG</code> <var>Offset</var></dt> 
<dd>Unused leftover from the patch structure.</dd> 
<dt><code>LONG</code> <var>PCSectionID</var></dt> 
<dd>ID of the section in which PC is located.</dd> 
<dt><code>LONG</code> <var>PCOffset</var></dt> 
<dd>Offset of the PC symbol within the section designated by <var>PCSectionID</var>.</dd> 
<dt><code>BYTE</code> <var>Type</var></dt> 
<dd>Describes what should happen if the expression evaluates to a non-zero value. <table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td>0</td> <td>Print a warning message, and continue linking normally.</td> </tr> <tr> <td>1</td> <td>Print an error message, so linking will fail, but allow other assertions to be evaluated.</td> </tr> <tr> <td>2</td> <td>Print a fatal error message, and abort immediately.</td> </tr> </table> </dd> 
<dt><code>LONG</code> <var>RPNSize</var></dt> 
<dd>Size of the <var>RPNExpr</var> below.</dd> 
<dt><code>BYTE</code> <var>RPNExpr</var>[RPNSize]</dt> 
<dd>The patch's value, encoded as a RPN expression (see RPN expressions).</dd> 
<dt><code>STRING</code> <var>Message</var></dt> 
<dd>The message displayed if the expression evaluates to a non-zero value. If empty, a generic message is displayed instead.</dd> </dl> </dd> 
<dt><code>ENDR</code></dt> <dd style="width: auto;"> </dd>
</dl> <h3>RPN expressions</h3>
<p>Expressions in the object file are stored as RPN, or “Reverse Polish Notation”, which is a notation that allows computing arbitrary expressions with just a simple stack. For example, the expression ‘<code>2 5 -</code>’ will first push the value “2” to the stack, then “5”. The ‘<code>-</code>’ operator pops two arguments from the stack, subtracts them, and then pushes back the result (“3”) on the stack. A well-formed RPN expression never tries to pop from an empty stack, and leaves exactly one value in it at the end.</p>
<p>RGBDS encodes RPN expressions as an array of <code>BYTE</code>s. The first byte encodes either an operator, or a literal, which consumes more <code>BYTE</code>s after it:</p>
<table> <tr> <td><b>Value</b></td> <td><b>Meaning</b></td> </tr> <tr> <td><code>$00</code></td> <td>Addition operator (‘<code>+</code>’)</td> </tr> <tr> <td><code>$01</code></td> <td>Subtraction operator (‘<code>-</code>’)</td> </tr> <tr> <td><code>$02</code></td> <td>Multiplication operator (‘<code>*</code>’)</td> </tr> <tr> <td><code>$03</code></td> <td>Division operator (‘<code>/</code>’)</td> </tr> <tr> <td><code>$04</code></td> <td>Modulo operator (‘<code>%</code>’)</td> </tr> <tr> <td><code>$05</code></td> <td>Negation (unary ‘<code>-</code>’)</td> </tr> <tr> <td><code>$06</code></td> <td>Exponent operator (‘<code>**</code>’)</td> </tr> <tr> <td><code>$10</code></td> <td>Bitwise OR operator (‘<code>|</code>’)</td> </tr> <tr> <td><code>$11</code></td> <td>Bitwise AND operator (‘<code>&amp;</code>’)</td> </tr> <tr> <td><code>$12</code></td> <td>Bitwise XOR operator (‘<code>^</code>’)</td> </tr> <tr> <td><code>$13</code></td> <td>Bitwise complement operator (unary ‘<code>~</code>’)</td> </tr> <tr> <td><code>$21</code></td> <td>Logical AND operator (‘<code>&amp;&amp;</code>’)</td> </tr> <tr> <td><code>$22</code></td> <td>Logical OR operator (‘<code>||</code>’)</td> </tr> <tr> <td><code>$23</code></td> <td>Logical complement operator (unary ‘<code>!</code>’)</td> </tr> <tr> <td><code>$30</code></td> <td>Equality operator (‘<code>==</code>’)</td> </tr> <tr> <td><code>$31</code></td> <td>Non-equality operator (‘<code>!=</code>’)</td> </tr> <tr> <td><code>$32</code></td> <td>Greater-than operator (‘<code>&gt;</code>’)</td> </tr> <tr> <td><code>$33</code></td> <td>Less-than operator (‘<code>&lt;</code>’)</td> </tr> <tr> <td><code>$34</code></td> <td>Greater-than-or-equal operator (‘<code>&gt;=</code>’)</td> </tr> <tr> <td><code>$35</code></td> <td>Less-than-or-equal operator (‘<code>&lt;=</code>’)</td> </tr> <tr> <td><code>$40</code></td> <td>Left shift operator (‘<code>&lt;&lt;</code>’)</td> </tr> <tr> <td><code>$41</code></td> <td>Arithmetic/signed right shift operator (‘<code>&gt;&gt;</code>’)</td> </tr> <tr> <td><code>$42</code></td> <td>Logical/unsigned right shift operator (‘<code>&gt;&gt;&gt;</code>’)</td> </tr> <tr> <td><code>$50</code></td> <td><code>BANK</code>(<var>symbol</var>); followed by the <var>symbol</var>'s <code>LONG</code> ID.</td> </tr> <tr> <td><code>$51</code></td> <td><code>BANK</code>(<var>section</var>); followed by the <var>section</var>'s <code>STRING</code> name.</td> </tr> <tr> <td><code>$52</code></td> <td>PC's <code>BANK</code>() (i.e. ‘<code>BANK(@)</code>’).</td> </tr> <tr> <td><code>$53</code></td> <td><code>SIZEOF</code>(<var>section</var>); followed by the <var>section</var>'s <code>STRING</code> name.</td> </tr> <tr> <td><code>$54</code></td> <td><code>STARTOF</code>(<var>section</var>); followed by the <var>section</var>'s <code>STRING</code> name.</td> </tr> <tr> <td><code>$55</code></td> <td><code>SIZEOF</code>(<var>sectiontype</var>); followed by the <var>sectiontype</var>'s <code>BYTE</code> value (see the <var>Type</var> values in Sections).</td> </tr> <tr> <td><code>$56</code></td> <td><code>STARTOF</code>(<var>sectiontype</var>); followed by the <var>sectiontype</var>'s <code>BYTE</code> value (see the <var>Type</var> values in Sections).</td> </tr> <tr> <td><code>$60</code></td> <td>‘<code>ldh</code>’ check. Checks if the value is a valid ‘<code>ldh</code>’ operand (see “Load Instructions” in gbz80(7)), i.e. that it is between either $00 and $FF, or $FF00 and $FFFF, both inclusive. The value is then ANDed with $00FF (‘<code>&amp; $FF</code>’).</td> </tr> <tr> <td><code>$61</code></td> <td>‘<code>rst</code>’ check. Checks if the value is a valid ‘<code>rst</code>’ vector (see “RST vec” in gbz80(7)), that is, one of $00, $08, $10, $18, $20, $28, $30, or $38. The value is then ORed with $C7 (‘<code>| $C7</code>’).</td> </tr> <tr> <td><code>$62</code></td> <td>‘<code>bit/res/set</code>’ check; followed by the instruction's <code>BYTE</code> mask. Checks if the value is a valid bit index (see e.g. “BIT u3, r8” in gbz80(7)), that is, from 0 to 7. The value is then ORed with the instruction's mask.</td> </tr> <tr> <td><code>$70</code></td> <td><code>HIGH</code> byte.</td> </tr> <tr> <td><code>$71</code></td> <td><code>LOW</code> byte.</td> </tr> <tr> <td><code>$72</code></td> <td><code>BITWIDTH</code> value.</td> </tr> <tr> <td><code>$73</code></td> <td><code>TZCOUNT</code> value.</td> </tr> <tr> <td><code>$80</code></td> <td>Integer literal; followed by the <code>LONG</code> integer.</td> </tr> <tr> <td><code>$81</code></td> <td>A symbol's value; followed by the symbol's <code>LONG</code> ID.</td> </tr>
</table> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgbasm(5), rgblink(1), rgblink(5), rgbfix(1), rgbgfx(1), gbz80(7), rgbds(7)</p> <h2>HISTORY</h2>
<p>rgbasm(1) and rgblink(1) were originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
