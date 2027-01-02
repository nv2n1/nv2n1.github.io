---
title: "rgblink(5)"
name: "rgblink"
section: "5"
letter: "r"
url: "/docs/linux/man/5-rgblink/"
description: "rgblink – linker script file format"
---

<p><code>rgblink</code> – linker script file format</p> <h2>DESCRIPTION</h2>
<p>The linker script is a file that allows specifying attributes for sections at link time, and in a centralized manner. There can only be one linker script per invocation of <code>rgblink</code>, but it can be split into several files (using the <code>INCLUDE</code> directive).</p> <h3>Basic syntax</h3>
<p>The linker script syntax is line-based. Each line may have a directive or section name, a comment, both, or neither. Whitespace (space and tab characters) is used to separate syntax elements, but is otherwise ignored.</p>
<p>Comments begin with a semicolon ‘<code>;</code>’ character, until the end of the line. They are simply ignored.</p>
<p>Keywords are composed of letters and digits (but they can't start with a digit); they are all case-insensitive.</p>
<p>Numbers can be written in a number of formats.</p>
<table> <tr> <td><b>Format type</b></td> <td><b>Possible prefixes</b></td> <td><b>Accepted characters</b></td> </tr> <tr> <td>Decimal</td> <td>none</td> <td>0123456789</td> </tr> <tr> <td>Hexadecimal</td> <td><code>$</code>, <code>0x</code>, <code>0X</code></td> <td>0123456789ABCDEF</td> </tr> <tr> <td>Octal</td> <td><code>&amp;</code>, <code>0o</code>, <code>0O</code></td> <td>01234567</td> </tr> <tr> <td>Binary</td> <td><code>%</code>, <code>0b</code>, <code>0B</code></td> <td>01</td> </tr>
</table>
<p>Underscores are also accepted in numbers, except at the beginning of one. This can be useful for grouping digits, like ‘<code>1_234</code>’ or ‘<code>$ff_80</code>’.</p>
<p>Strings begin with a double quote, and end at the next (non-escaped) double quote. Strings must not contain literal newline characters. Most of the same character escapes as rgbasm(5) are supported, specifically ‘<code>\\</code>’, ‘<code>\&quot;</code>’, ‘<code>\n</code>’, ‘<code>\r</code>’, ‘<code>\t</code>’, and ‘<code>\0</code>’. Other backslash escape sequences in rgbasm(5) are only relevant to assembly code and do not apply in linker scripts.</p> <h3>Directives</h3>
<dl> 
<dt>Including other files</dt> 
<dd>‘<code><code>INCLUDE</code> <var>path</var></code>’ acts as if the contents of the file at <var>path</var> were copy-pasted in place of the <code>INCLUDE</code> directive. <var>path</var> must be a string.</dd> 
<dt>Specifying the active bank</dt> 
<dd>The active bank can be set by specifying its type (memory region) and number. The possible types are: <code>ROM0</code>, <code>ROMX</code>, <code>VRAM</code>, <code>SRAM</code>, <code>WRAM0</code>, <code>WRAMX</code>, <code>OAM</code>, and <code>HRAM</code>. The bank number can be omitted from the types that only contain a single bank, which are: <code>ROM0</code>, <code>ROMX</code> if <code>-t</code> is passed to rgblink(1), <code>VRAM</code> if <code>-d</code> is passed to rgblink(1), <code>WRAM0</code>, <code>WRAMX</code> if <code>-w</code> is passed to rgblink(1), <code>OAM</code>, and <code>HRAM</code>. (<code>SRAM</code> is the only type that can never have its bank number omitted.) <p>After a bank specification, the “current address” is set to the last value it had for that bank. If the bank has never been active thus far, the “current address” defaults to the beginning of the bank (e.g. $4000 for <code>ROMX</code> sections).</p> <p>Instead of giving a bank number, the keyword <code>FLOATING</code> can be used instead; this sets the type of the subsequent sections without binding them to a particular bank. (If the type only allows a single bank, e.g. <code>ROM0</code>, then <code>FLOATING</code> is valid but redundant and has no effect.) Since no particular section is active, the “current address” is made floating (as if by a ‘<code><code>FLOATING</code></code>’ directive), and <code>ORG</code> is not allowed.</p> </dd> 
<dt>Changing the current address</dt> 
<dd>A bank must be active for any of these directives to be used. <p>‘<code><code>ORG</code> <var>addr</var></code>’ sets the “current address” to <var>addr</var>. This directive cannot be used to move the address backwards: <var>addr</var> must be greater than or equal to the “current address”.</p> <p>‘<code><code>FLOATING</code></code>’ causes all sections between it and the next <code>ORG</code> or bank specification to be placed at addresses automatically determined by <code>rgblink</code>. (It is, however, compatible with <code>ALIGN</code> below.)</p> <p>‘<code><code>ALIGN</code> <var>addr</var>, <var>offset</var></code>’ increases the “current address” until it is aligned to the specified boundary (i.e. the <var>align</var> lowest bits of the address are equal to <var>offset</var>). If <var>offset</var> is omitted, it is implied to be 0. For example, if the “current address” is $0007, ‘<code>ALIGN 8</code>’ would set it to $0100, and ‘<code>ALIGN 8, 10</code>’ would set it to $000A.</p> <p>‘<code><code>DS</code> <var>size</var></code>’ increases the “current address” by <var>size</var>. The gap is not allocated, so smaller floating sections can later be placed there.</p> </dd>
</dl> <h3>Section placement</h3>
<p>A section can be placed simply by naming it (with a string). Its bank is set to the active bank, and its address to the “current address”. Any constraints the section already possesses (whether from earlier in the linker script, or from the object files being linked) must be consistent with what the linker script specifies: the section's type must match, the section's bank number (if set) must match the active bank, etc. In particular, if the section has an alignment constraint, the address at which it is placed by the linker script must obey that constraint; otherwise, an error will occur.</p>
<p>After a section is placed, the “current address” is increased by the section's size. This must not increase it past the end of the active memory region.</p>
<p>The section must have been defined in the object files being linked, unless the section name is followed by the keyword <code>OPTIONAL</code>.</p> <h2>EXAMPLES</h2> <pre>; This line contains only a comment
ROMX $F            ; start a bank
  &quot;Some functions&quot; ; a section name
  ALIGN 8          ; a directive
  &quot;Some \&quot;array\&quot;&quot;

WRAMX 2            ; start another bank
  org $d123        ; another directive
  &quot;Some variables&quot;</pre> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgbasm(5), rgblink(1), rgbfix(1), rgbgfx(1), gbz80(7), rgbds(5), rgbds(7)</p> <h2>HISTORY</h2>
<p>rgblink(1) was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
