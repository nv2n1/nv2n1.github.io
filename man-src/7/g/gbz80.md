---
title: "gbz80(7)"
name: "gbz80"
section: "7"
letter: "g"
url: "/docs/linux/man/7-gbz80/"
description: "gbz80 – Game Boy CPU instruction reference"
---

<p><code>gbz80</code> – Game Boy CPU instruction reference</p> <h2>DESCRIPTION</h2>
<p>This is the list of instructions supported by rgbasm(1), including a short description, the number of bytes needed to encode them and the number of CPU cycles at 1MHz (or 2MHz in GBC double speed mode) needed to complete them.</p>
<p>Instructons are documented according to the syntax accepted by rgbasm(1), which does not always match one-to-one with the way instructions are <a href="https://gbdev.io/gb-opcodes/optables/">encoded</a>.</p>
<p>Note: All arithmetic and logic instructions that use register <b>A</b> as a destination can omit the destination, since it is assumed to be register <b>A</b> by default. So the following two lines have the same effect:</p> <pre>    OR A,B
    OR B</pre> <p>Furthermore, the <b>CPL</b> instruction can take an optional <b>A</b> destination, since it can only be register <b>A</b>. So the following two lines have the same effect:</p> <pre>    CPL
    CPL A</pre> <h2>LEGEND</h2>
<p>List of abbreviations used in this document.</p>
<dl> 
<dt><var>r8</var></dt> 
<dd>Any of the 8-bit registers (<b>A</b>, <b>B</b>, <b>C</b>, <b>D</b>, <b>E</b>, <b>H</b>, <b>L</b>).</dd> 
<dt><var>r16</var></dt> 
<dd>Any of the general-purpose 16-bit registers (<b>BC</b>, <b>DE</b>, <b>HL</b>).</dd> 
<dt><var>n8</var></dt> 
<dd>8-bit integer constant (signed or unsigned, <b>-128</b> to <b>255</b>).</dd> 
<dt><var>n16</var></dt> 
<dd>16-bit integer constant (signed or unsigned, <b>-32768</b> to <b>65535</b>).</dd> 
<dt><var>e8</var></dt> 
<dd>8-bit signed offset (<b>-128</b> to <b>127</b>).</dd> 
<dt><var>u3</var></dt> 
<dd>3-bit unsigned bit index (<b>0</b> to <b>7</b>, with <b>0</b> as the least significant bit).</dd> 
<dt><var>cc</var></dt> 
<dd>A condition code: <dl> 
<dt><b>Z</b></dt> 
<dd>Execute if Z is set.</dd> 
<dt><b>NZ</b></dt> 
<dd>Execute if Z is not set.</dd> 
<dt><b>C</b></dt> 
<dd>Execute if C is set.</dd> 
<dt><b>NC</b></dt> 
<dd>Execute if C is not set.</dd> </dl> </dd> 
<dt><var>vec</var></dt> 
<dd>An <b>RST</b> vector (0x00, 0x08, 0x10, 0x18, 0x20, 0x28, 0x30, and 0x38).</dd>
</dl> <h2>INSTRUCTION OVERVIEW</h2> <h3>Load instructions</h3>
<dl> 
<dt>LD r8,r8</dt> 
 
<dt>LD r8,n8</dt> 
 
<dt>LD r16,n16</dt> 
 
<dt>LD [HL],r8</dt> 
 
<dt>LD [HL],n8</dt> 
 
<dt>LD r8,[HL]</dt> 
 
<dt>LD [r16],A</dt> 
 
<dt>LD [n16],A</dt> 
 
<dt>LDH [n16],A</dt> 
 
<dt>LDH [C],A</dt> 
 
<dt>LD A,[r16]</dt> 
 
<dt>LD A,[n16]</dt> 
 
<dt>LDH A,[n16]</dt> 
 
<dt>LDH A,[C]</dt> 
 
<dt>LD [HLI],A</dt> 
 
<dt>LD [HLD],A</dt> 
 
<dt>LD A,[HLI]</dt> 
 
<dt>LD A,[HLD]</dt> 

</dl> <h3>8-bit arithmetic instructions</h3>
<dl> 
<dt>ADC A,r8</dt> 
 
<dt>ADC A,[HL]</dt> 
 
<dt>ADC A,n8</dt> 
 
<dt>ADD A,r8</dt> 
 
<dt>ADD A,[HL]</dt> 
 
<dt>ADD A,n8</dt> 
 
<dt>CP A,r8</dt> 
 
<dt>CP A,[HL]</dt> 
 
<dt>CP A,n8</dt> 
 
<dt>DEC r8</dt> 
 
<dt>DEC [HL]</dt> 
 
<dt>INC r8</dt> 
 
<dt>INC [HL]</dt> 
 
<dt>SBC A,r8</dt> 
 
<dt>SBC A,[HL]</dt> 
 
<dt>SBC A,n8</dt> 
 
<dt>SUB A,r8</dt> 
 
<dt>SUB A,[HL]</dt> 
 
<dt>SUB A,n8</dt> 

</dl> <h3>16-bit arithmetic instructions</h3>
<dl> 
<dt>ADD HL,r16</dt> 
 
<dt>DEC r16</dt> 
 
<dt>INC r16</dt> 

</dl> <h3>Bitwise logic instructions</h3>
<dl> 
<dt>AND A,r8</dt> 
 
<dt>AND A,[HL]</dt> 
 
<dt>AND A,n8</dt> 
 
<dt>CPL</dt> 
 
<dt>OR A,r8</dt> 
 
<dt>OR A,[HL]</dt> 
 
<dt>OR A,n8</dt> 
 
<dt>XOR A,r8</dt> 
 
<dt>XOR A,[HL]</dt> 
 
<dt>XOR A,n8</dt> 

</dl> <h3>Bit flag instructions</h3>
<dl> 
<dt>BIT u3,r8</dt> 
 
<dt>BIT u3,[HL]</dt> 
 
<dt>RES u3,r8</dt> 
 
<dt>RES u3,[HL]</dt> 
 
<dt>SET u3,r8</dt> 
 
<dt>SET u3,[HL]</dt> 

</dl> <h3>Bit shift instructions</h3>
<dl> 
<dt>RL r8</dt> 
 
<dt>RL [HL]</dt> 
 
<dt>RLA</dt> 
 
<dt>RLC r8</dt> 
 
<dt>RLC [HL]</dt> 
 
<dt>RLCA</dt> 
 
<dt>RR r8</dt> 
 
<dt>RR [HL]</dt> 
 
<dt>RRA</dt> 
 
<dt>RRC r8</dt> 
 
<dt>RRC [HL]</dt> 
 
<dt>RRCA</dt> 
 
<dt>SLA r8</dt> 
 
<dt>SLA [HL]</dt> 
 
<dt>SRA r8</dt> 
 
<dt>SRA [HL]</dt> 
 
<dt>SRL r8</dt> 
 
<dt>SRL [HL]</dt> 
 
<dt>SWAP r8</dt> 
 
<dt>SWAP [HL]</dt> 

</dl> <h3>Jumps and subroutine instructions</h3>
<dl> 
<dt>CALL n16</dt> 
 
<dt>CALL cc,n16</dt> 
 
<dt>JP HL</dt> 
 
<dt>JP n16</dt> 
 
<dt>JP cc,n16</dt> 
 
<dt>JR n16</dt> 
 
<dt>JR cc,n16</dt> 
 
<dt>RET cc</dt> 
 
<dt>RET</dt> 
 
<dt>RETI</dt> 
 
<dt>RST vec</dt> 

</dl> <h3>Carry flag instructions</h3>
<dl> 
<dt>CCF</dt> 
 
<dt>SCF</dt> 

</dl> <h3>Stack manipulation instructions</h3>
<dl> 
<dt>ADD HL,SP</dt> 
 
<dt>ADD SP,e8</dt> 
 
<dt>DEC SP</dt> 
 
<dt>INC SP</dt> 
 
<dt>LD SP,n16</dt> 
 
<dt>LD [n16],SP</dt> 
 
<dt>LD HL,SP+e8</dt> 
 
<dt>LD SP,HL</dt> 
 
<dt>POP AF</dt> 
 
<dt>POP r16</dt> 
 
<dt>PUSH AF</dt> 
 
<dt>PUSH r16</dt> 

</dl> <h3>Interrupt-related instructions</h3>
<dl> 
<dt>DI</dt> 
 
<dt>EI</dt> 
 
<dt>HALT</dt> 

</dl> <h3>Miscellaneous instructions</h3>
<dl> 
<dt>DAA</dt> 
 
<dt>NOP</dt> 
 
<dt>STOP</dt> 

</dl> <h2>INSTRUCTION REFERENCE</h2> <h3>ADC A,r8</h3>
<p>Add the value in <var>r8</var> plus the carry flag to <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 3.</dd> 
<dt><b>C</b></dt> 
<dd>Set if overflow from bit 7.</dd>
</dl> <h3>ADC A,[HL]</h3>
<p>Add the byte pointed to by <b>HL</b> plus the carry flag to <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See ADC A,r8</p> <h3>ADC A,n8</h3>
<p>Add the value <var>n8</var> plus the carry flag to <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See ADC A,r8</p> <h3>ADD A,r8</h3>
<p>Add the value in <var>r8</var> to <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 3.</dd> 
<dt><b>C</b></dt> 
<dd>Set if overflow from bit 7.</dd>
</dl> <h3>ADD A,[HL]</h3>
<p>Add the byte pointed to by <b>HL</b> to <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See ADD A,r8</p> <h3>ADD A,n8</h3>
<p>Add the value <var>n8</var> to <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See ADD A,r8</p> <h3>ADD HL,r16</h3>
<p>Add the value in <var>r16</var> to <b>HL</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 11.</dd> 
<dt><b>C</b></dt> 
<dd>Set if overflow from bit 15.</dd>
</dl> <h3>ADD HL,SP</h3>
<p>Add the value in <b>SP</b> to <b>HL</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See ADD HL,r16</p> <h3>ADD SP,e8</h3>
<p>Add the signed value <var>e8</var> to <b>SP</b>.</p>
<p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 3.</dd> 
<dt><b>C</b></dt> 
<dd>Set if overflow from bit 7.</dd>
</dl> <h3>AND A,r8</h3>
<p>Set <b>A</b> to the bitwise AND between the value in <var>r8</var> and <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>1</dd> 
<dt><b>C</b></dt> 
<dd>0</dd>
</dl> <h3>AND A,[HL]</h3>
<p>Set <b>A</b> to the bitwise AND between the byte pointed to by <b>HL</b> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See AND A,r8</p> <h3>AND A,n8</h3>
<p>Set <b>A</b> to the bitwise AND between the value <var>n8</var> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See AND A,r8</p> <h3>BIT u3,r8</h3>
<p>Test bit <var>u3</var> in register <var>r8</var>, set the zero flag if bit not set.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if the selected bit is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>1</dd>
</dl> <h3>BIT u3,[HL]</h3>
<p>Test bit <var>u3</var> in the byte pointed by <b>HL</b>, set the zero flag if bit not set.</p>
<p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags: See BIT u3,r8</p> <h3>CALL n16</h3>
<p>Call address <var>n16</var>.</p>
<p>This pushes the address of the instruction after the <b>CALL</b> on the stack, such that RET can pop it later; then, it executes an implicit JP n16.</p>
<p>Cycles: 6</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>CALL cc,n16</h3>
<p>Call address <var>n16</var> if condition <var>cc</var> is met.</p>
<p>Cycles: 6 taken / 3 untaken</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>CCF</h3>
<p>Complement Carry Flag.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Inverted.</dd>
</dl> <h3>CP A,r8</h3>
<p>ComPare the value in <b>A</b> with the value in <var>r8</var>.</p>
<p>This subtracts the value in <var>r8</var> from <b>A</b> and sets flags accordingly, but discards the result.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>1</dd> 
<dt><b>H</b></dt> 
<dd>Set if borrow from bit 4.</dd> 
<dt><b>C</b></dt> 
<dd>Set if borrow (i.e. if <var>r8</var> &gt; <b>A</b>).</dd>
</dl> <h3>CP A,[HL]</h3>
<p>ComPare the value in <b>A</b> with the byte pointed to by <b>HL</b>.</p>
<p>This subtracts the byte pointed to by <b>HL</b> from <b>A</b> and sets flags accordingly, but discards the result.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See CP A,r8</p> <h3>CP A,n8</h3>
<p>ComPare the value in <b>A</b> with the value <var>n8</var>.</p>
<p>This subtracts the value <var>n8</var> from <b>A</b> and sets flags accordingly, but discards the result.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See CP A,r8</p> <h3>CPL</h3>
<p>ComPLement accumulator (<b>A</b> = <b>~A</b>); also called bitwise NOT.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>N</b></dt> 
<dd>1</dd> 
<dt><b>H</b></dt> 
<dd>1</dd>
</dl> <h3>DAA</h3>
<p>Decimal Adjust Accumulator.</p>
<p>Designed to be used after performing an arithmetic instruction (<b>ADD</b>, <b>ADC</b>, <b>SUB</b>, <b>SBC</b>) whose inputs were in Binary-Coded Decimal (BCD), adjusting the result to likewise be in BCD.</p>
<p>The exact behavior of this instruction depends on the state of the subtract flag <b>N</b>:</p> <dl> 
<dt>If the subtract flag <b>N</b> is set:</dt> 
<dd> <ol> <li>Initialize the adjustment to 0.</li> <li>If the half-carry flag <b>H</b> is set, then add $6 to the adjustment.</li> <li>If the carry flag is set, then add $60 to the adjustment.</li> <li>Subtract the adjustment from <b>A</b>.</li> </ol> </dd> 
<dt>If the subtract flag <b>N</b> is not set:</dt> 
<dd> <ol> <li>Initialize the adjustment to 0.</li> <li>If the half-carry flag <b>H</b> is set or <b>A</b> &amp; $F &gt; $9, then add $6 to the adjustment.</li> <li>If the carry flag is set or <b>A</b> &gt; $99, then add $60 to the adjustment and set the carry flag.</li> <li>Add the adjustment to <b>A</b>.</li> </ol> </dd>
</dl> <p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set or unaffected depending on the operation.</dd>
</dl> <h3>DEC r8</h3>
<p>Decrement the value in register <var>r8</var> by 1.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>1</dd> 
<dt><b>H</b></dt> 
<dd>Set if borrow from bit 4.</dd>
</dl> <h3>DEC [HL]</h3>
<p>Decrement the byte pointed to by <b>HL</b> by 1.</p>
<p>Cycles: 3</p>
<p>Bytes: 1</p>
<p>Flags: See DEC r8</p> <h3>DEC r16</h3>
<p>Decrement the value in register <var>r16</var> by 1.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>DEC SP</h3>
<p>Decrement the value in register <b>SP</b> by 1.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>DI</h3>
<p>Disable Interrupts by clearing the <b>IME</b> flag.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>EI</h3>
<p>Enable Interrupts by setting the <b>IME</b> flag.</p>
<p>The flag is only set <i>after</i> the instruction following <b>EI</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>HALT</h3>
<p>Enter CPU low-power consumption mode until an interrupt occurs.</p>
<p>The exact behavior of this instruction depends on the state of the <b>IME</b> flag, and whether interrupts are pending (i.e. whether ‘<code>[IE] &amp; [IF]</code>’ is non-zero):</p> <dl> 
<dt>If the <b>IME</b> flag is set:</dt> 
<dd>The CPU enters low-power mode until <i>after</i> an interrupt is about to be serviced. The handler is executed normally, and the CPU resumes execution after the <code>HALT</code> when that returns.</dd> 
<dt>If the <b>IME</b> flag is not set, and no interrupts are pending:</dt> 
<dd>As soon as an interrupt becomes pending, the CPU resumes execution. This is like the above, except that the handler is <i>not</i> called.</dd> 
<dt>If the <b>IME</b> flag is not set, and some interrupt is pending:</dt> 
<dd>The CPU continues execution after the <code>HALT</code>, but the byte after it is read twice in a row (<b>PC</b> is not incremented, due to a hardware bug).</dd>
</dl> <p>Cycles: -</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>INC r8</h3>
<p>Increment the value in register <var>r8</var> by 1.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 3.</dd>
</dl> <h3>INC [HL]</h3>
<p>Increment the byte pointed to by <b>HL</b> by 1.</p>
<p>Cycles: 3</p>
<p>Bytes: 1</p>
<p>Flags: See INC r8</p> <h3>INC r16</h3>
<p>Increment the value in register <var>r16</var> by 1.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>INC SP</h3>
<p>Increment the value in register <b>SP</b> by 1.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>JP n16</h3>
<p>Jump to address <var>n16</var>; effectively, copy <var>n16</var> into <b>PC</b>.</p>
<p>Cycles: 4</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>JP cc,n16</h3>
<p>Jump to address <var>n16</var> if condition <var>cc</var> is met.</p>
<p>Cycles: 4 taken / 3 untaken</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>JP HL</h3>
<p>Jump to address in <b>HL</b>; effectively, copy the value in register <b>HL</b> into <b>PC</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>JR n16</h3>
<p>Relative Jump to address <var>n16</var>.</p>
<p>The target address <var>n16</var> is <i>encoded</i> as a signed 8-bit offset from the address immediately following the <code>JR</code> instruction, so it must be between <b>-128</b> and <b>127</b> bytes away. For example:</p> <pre>    JR Label  ; no-op; encoded offset of 0
Label:
    JR Label  ; infinite loop; encoded offset of -2</pre> <p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>JR cc,n16</h3>
<p>Relative Jump to address <var>n16</var> if condition <var>cc</var> is met.</p>
<p>The target address <var>n16</var> is <i>encoded</i> as a signed 8-bit offset from the address immediately following the <code>JR</code> instruction, so it must be between <b>-128</b> and <b>127</b> bytes away.</p>
<p>Cycles: 3 taken / 2 untaken</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>LD r8,r8</h3>
<p>Copy (aka Load) the value in register on the right into the register on the left.</p>
<p>Storing a register into itself is a no-op; however, some Game Boy emulators interpret <b>LD B,B</b> as a breakpoint, or <b>LD D,D</b> as a debug message (such as <a href="https://bgb.bircd.org/manual.html#expressions">BGB</a>).</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>LD r8,n8</h3>
<p>Copy the value <var>n8</var> into register <var>r8</var>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>LD r16,n16</h3>
<p>Copy the value <var>n16</var> into register <var>r16</var>.</p>
<p>Cycles: 3</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>LD [HL],r8</h3>
<p>Copy the value in register <var>r8</var> into the byte pointed to by <b>HL</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>LD [HL],n8</h3>
<p>Copy the value <var>n8</var> into the byte pointed to by <b>HL</b>.</p>
<p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>LD r8,[HL]</h3>
<p>Copy the value pointed to by <b>HL</b> into register <var>r8</var>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>LD [r16],A</h3>
<p>Copy the value in register <b>A</b> into the byte pointed to by <var>r16</var>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>LD [n16],A</h3>
<p>Copy the value in register <b>A</b> into the byte at address <var>n16</var>.</p>
<p>Cycles: 4</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>LDH [n16],A</h3>
<p>Copy the value in register <b>A</b> into the byte at address <var>n16</var>.</p>
<p>The destination address <var>n16</var> is <i>encoded</i> as its 8-bit low byte and assumes a high byte of $FF, so it must be between $FF00 and $FFFF.</p>
<p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>LDH [C],A</h3>
<p>Copy the value in register <b>A</b> into the byte at address $FF00+C.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD [$FF00+C],A</code>’.</p> <h3>LD A,[r16]</h3>
<p>Copy the byte pointed to by <var>r16</var> into register <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>LD A,[n16]</h3>
<p>Copy the byte at address <var>n16</var> into register <b>A</b>.</p>
<p>Cycles: 4</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>LDH A,[n16]</h3>
<p>Copy the byte at address <var>n16</var> into register <b>A</b>.</p>
<p>The source address <var>n16</var> is <i>encoded</i> as its 8-bit low byte and assumes a high byte of $FF, so it must be between $FF00 and $FFFF.</p>
<p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>LDH A,[C]</h3>
<p>Copy the byte at address $FF00+C into register <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD A,[$FF00+C]</code>’.</p> <h3>LD [HLI],A</h3>
<p>Copy the value in register <b>A</b> into the byte pointed by <b>HL</b> and increment <b>HL</b> afterwards.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD [HL+],A</code>’, or ‘<code>LDI [HL],A</code>’.</p> <h3>LD [HLD],A</h3>
<p>Copy the value in register <b>A</b> into the byte pointed by <b>HL</b> and decrement <b>HL</b> afterwards.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD [HL-],A</code>’, or ‘<code>LDD [HL],A</code>’.</p> <h3>LD A,[HLD]</h3>
<p>Copy the byte pointed to by <b>HL</b> into register <b>A</b>, and decrement <b>HL</b> afterwards.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD A,[HL-]</code>’, or ‘<code>LDD A,[HL]</code>’.</p> <h3>LD A,[HLI]</h3>
<p>Copy the byte pointed to by <b>HL</b> into register <b>A</b>, and increment <b>HL</b> afterwards.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p>
<p>This is sometimes written as ‘<code>LD A,[HL+]</code>’, or ‘<code>LDI A,[HL]</code>’.</p> <h3>LD SP,n16</h3>
<p>Copy the value <var>n16</var> into register <b>SP</b>.</p>
<p>Cycles: 3</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>LD [n16],SP</h3>
<p>Copy <b>SP</b> &amp; $FF at address <var>n16</var> and <b>SP</b> &gt;&gt; 8 at address <var>n16</var> + 1.</p>
<p>Cycles: 5</p>
<p>Bytes: 3</p>
<p>Flags: None affected.</p> <h3>LD HL,SP+e8</h3>
<p>Add the signed value <var>e8</var> to <b>SP</b> and copy the result in <b>HL</b>.</p>
<p>Cycles: 3</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>Set if overflow from bit 3.</dd> 
<dt><b>C</b></dt> 
<dd>Set if overflow from bit 7.</dd>
</dl> <h3>LD SP,HL</h3>
<p>Copy register <b>HL</b> into register <b>SP</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>NOP</h3>
<p>No OPeration.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>OR A,r8</h3>
<p>Set <b>A</b> to the bitwise OR between the value in <var>r8</var> and <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>0</dd>
</dl> <h3>OR A,[HL]</h3>
<p>Set <b>A</b> to the bitwise OR between the byte pointed to by <b>HL</b> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See OR A,r8</p> <h3>OR A,n8</h3>
<p>Set <b>A</b> to the bitwise OR between the value <var>n8</var> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See OR A,r8</p> <h3>POP AF</h3>
<p>Pop register <b>AF</b> from the stack. This is roughly equivalent to the following <i>imaginary</i> instructions:</p> <pre>    LD F, [SP]  ; See below for individual flags
    INC SP
    LD A, [SP]
    INC SP</pre> <p>Cycles: 3</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set from bit 7 of the popped low byte.</dd> 
<dt><b>N</b></dt> 
<dd>Set from bit 6 of the popped low byte.</dd> 
<dt><b>H</b></dt> 
<dd>Set from bit 5 of the popped low byte.</dd> 
<dt><b>C</b></dt> 
<dd>Set from bit 4 of the popped low byte.</dd>
</dl> <h3>POP r16</h3>
<p>Pop register <var>r16</var> from the stack. This is roughly equivalent to the following <i>imaginary</i> instructions:</p> <pre>    LD LOW(r16), [SP]   ; C, E or L
    INC SP
    LD HIGH(r16), [SP]  ; B, D or H
    INC SP</pre> <p>Cycles: 3</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>PUSH AF</h3>
<p>Push register <b>AF</b> into the stack. This is roughly equivalent to the following <i>imaginary</i> instructions:</p> <pre>    DEC SP
    LD [SP], A
    DEC SP
    LD [SP], F.Z &lt;&lt; 7 | F.N &lt;&lt; 6 | F.H &lt;&lt; 5 | F.C &lt;&lt; 4</pre> <p>Cycles: 4</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>PUSH r16</h3>
<p>Push register <var>r16</var> into the stack. This is roughly equivalent to the following <i>imaginary</i> instructions:</p> <pre>    DEC SP
    LD [SP], HIGH(r16)  ; B, D or H
    DEC SP
    LD [SP], LOW(r16)   ; C, E or L</pre> <p>Cycles: 4</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>RES u3,r8</h3>
<p>Set bit <var>u3</var> in register <var>r8</var> to 0. Bit 0 is the rightmost one, bit 7 the leftmost one.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>RES u3,[HL]</h3>
<p>Set bit <var>u3</var> in the byte pointed by <b>HL</b> to 0. Bit 0 is the rightmost one, bit 7 the leftmost one.</p>
<p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>RET</h3>
<p>Return from subroutine. This is basically a <b>POP PC</b> (if such an instruction existed). See POP r16 for an explanation of how <b>POP</b> works.</p>
<p>Cycles: 4</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>RET cc</h3>
<p>Return from subroutine if condition <var>cc</var> is met.</p>
<p>Cycles: 5 taken / 2 untaken</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>RETI</h3>
<p>Return from subroutine and enable interrupts. This is basically equivalent to executing EI then RET, meaning that <b>IME</b> is set right after this instruction.</p>
<p>Cycles: 4</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>RL r8</h3>
<p>Rotate bits in register <var>r8</var> left, through the carry flag.</p> <pre>  ┏━ Flags ━┓ ┏━━━━━━━ r8 ━━━━━━┓
┌─╂─   C   ←╂─╂─ b7 ← ... ← b0 ←╂─┐
│ ┗━━━━━━━━━┛ ┗━━━━━━━━━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RL [HL]</h3>
<p>Rotate the byte pointed to by <b>HL</b> left, through the carry flag.</p> <pre>  ┏━ Flags ━┓ ┏━━━━━━ [HL] ━━━━━┓
┌─╂─   C   ←╂─╂─ b7 ← ... ← b0 ←╂─┐
│ ┗━━━━━━━━━┛ ┗━━━━━━━━━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See RL r8</p> <h3>RLA</h3>
<p>Rotate register <b>A</b> left, through the carry flag.</p> <pre>  ┏━ Flags ━┓ ┏━━━━━━━ A ━━━━━━━┓
┌─╂─   C   ←╂─╂─ b7 ← ... ← b0 ←╂─┐
│ ┗━━━━━━━━━┛ ┗━━━━━━━━━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RLC r8</h3>
<p>Rotate register <var>r8</var> left.</p> <pre>┏━ Flags ━┓   ┏━━━━━━━ r8 ━━━━━━┓
┃    C   ←╂─┬─╂─ b7 ← ... ← b0 ←╂─┐
┗━━━━━━━━━┛ │ ┗━━━━━━━━━━━━━━━━━┛ │
            └─────────────────────┘</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RLC [HL]</h3>
<p>Rotate the byte pointed to by <b>HL</b> left.</p> <pre>┏━ Flags ━┓   ┏━━━━━━ [HL] ━━━━━┓
┃    C   ←╂─┬─╂─ b7 ← ... ← b0 ←╂─┐
┗━━━━━━━━━┛ │ ┗━━━━━━━━━━━━━━━━━┛ │
            └─────────────────────┘</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See RLC r8</p> <h3>RLCA</h3>
<p>Rotate register <b>A</b> left.</p> <pre>┏━ Flags ━┓   ┏━━━━━━━ A ━━━━━━━┓
┃    C   ←╂─┬─╂─ b7 ← ... ← b0 ←╂─┐
┗━━━━━━━━━┛ │ ┗━━━━━━━━━━━━━━━━━┛ │
            └─────────────────────┘</pre> <p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RR r8</h3>
<p>Rotate register <var>r8</var> right, through the carry flag.</p> <pre>  ┏━━━━━━━ r8 ━━━━━━┓ ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─╂→   C   ─╂─┐
│ ┗━━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RR [HL]</h3>
<p>Rotate the byte pointed to by <b>HL</b> right, through the carry flag.</p> <pre>  ┏━━━━━━ [HL] ━━━━━┓ ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─╂→   C   ─╂─┐
│ ┗━━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See RR r8</p> <h3>RRA</h3>
<p>Rotate register <b>A</b> right, through the carry flag.</p> <pre>  ┏━━━━━━━ A ━━━━━━━┓ ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─╂→   C   ─╂─┐
│ ┗━━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛ │
└─────────────────────────────────┘</pre> <p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RRC r8</h3>
<p>Rotate register <var>r8</var> right.</p> <pre>  ┏━━━━━━━ r8 ━━━━━━┓   ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─┬─╂→   C    ┃
│ ┗━━━━━━━━━━━━━━━━━┛ │ ┗━━━━━━━━━┛
└─────────────────────┘</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RRC [HL]</h3>
<p>Rotate the byte pointed to by <b>HL</b> right.</p> <pre>  ┏━━━━━━ [HL] ━━━━━┓   ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─┬─╂→   C    ┃
│ ┗━━━━━━━━━━━━━━━━━┛ │ ┗━━━━━━━━━┛
└─────────────────────┘</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See RRC r8</p> <h3>RRCA</h3>
<p>Rotate register <b>A</b> right.</p> <pre>  ┏━━━━━━━ A ━━━━━━━┓   ┏━ Flags ━┓
┌─╂→ b7 → ... → b0 ─╂─┬─╂→   C    ┃
│ ┗━━━━━━━━━━━━━━━━━┛ │ ┗━━━━━━━━━┛
└─────────────────────┘</pre> <p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>0</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>RST vec</h3>
<p>Call address <var>vec</var>. This is a shorter and faster equivalent to CALL for suitable values of <var>vec</var>.</p>
<p>Cycles: 4</p>
<p>Bytes: 1</p>
<p>Flags: None affected.</p> <h3>SBC A,r8</h3>
<p>Subtract the value in <var>r8</var> and the carry flag from <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>1</dd> 
<dt><b>H</b></dt> 
<dd>Set if borrow from bit 4.</dd> 
<dt><b>C</b></dt> 
<dd>Set if borrow (i.e. if (<var>r8</var> + carry) &gt; <b>A</b>).</dd>
</dl> <h3>SBC A,[HL]</h3>
<p>Subtract the byte pointed to by <b>HL</b> and the carry flag from <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See SBC A,r8</p> <h3>SBC A,n8</h3>
<p>Subtract the value <var>n8</var> and the carry flag from <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See SBC A,r8</p> <h3>SCF</h3>
<p>Set Carry Flag.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>1</dd>
</dl> <h3>SET u3,r8</h3>
<p>Set bit <var>u3</var> in register <var>r8</var> to 1. Bit 0 is the rightmost one, bit 7 the leftmost one.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>SET u3,[HL]</h3>
<p>Set bit <var>u3</var> in the byte pointed by <b>HL</b> to 1. Bit 0 is the rightmost one, bit 7 the leftmost one.</p>
<p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>SLA r8</h3>
<p>Shift Left Arithmetically register <var>r8</var>.</p> <pre>┏━ Flags ━┓ ┏━━━━━━━ r8 ━━━━━━┓
┃    C   ←╂─╂─ b7 ← ... ← b0 ←╂─ 0
┗━━━━━━━━━┛ ┗━━━━━━━━━━━━━━━━━┛</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>SLA [HL]</h3>
<p>Shift Left Arithmetically the byte pointed to by <b>HL</b>.</p> <pre>┏━ Flags ━┓ ┏━━━━━━ [HL] ━━━━━┓
┃    C   ←╂─╂─ b7 ← ... ← b0 ←╂─ 0
┗━━━━━━━━━┛ ┗━━━━━━━━━━━━━━━━━┛</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See SLA r8</p> <h3>SRA r8</h3>
<p>Shift Right Arithmetically register <var>r8</var> (bit 7 of <var>r8</var> is unchanged).</p> <pre>┏━━━━━━ r8 ━━━━━━┓ ┏━ Flags ━┓
┃ b7 → ... → b0 ─╂─╂→   C    ┃
┗━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>SRA [HL]</h3>
<p>Shift Right Arithmetically the byte pointed to by <b>HL</b> (bit 7 of the byte pointed to by <b>HL</b> is unchanged).</p> <pre>┏━━━━━ [HL] ━━━━━┓ ┏━ Flags ━┓
┃ b7 → ... → b0 ─╂─╂→   C    ┃
┗━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See SRA r8</p> <h3>SRL r8</h3>
<p>Shift Right Logically register <var>r8</var>.</p> <pre>   ┏━━━━━━━ r8 ━━━━━━┓ ┏━ Flags ━┓
0 ─╂→ b7 → ... → b0 ─╂─╂→   C    ┃
   ┗━━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛</pre> <p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>Set according to result.</dd>
</dl> <h3>SRL [HL]</h3>
<p>Shift Right Logically the byte pointed to by <b>HL</b>.</p> <pre>   ┏━━━━━━ [HL] ━━━━━┓ ┏━ Flags ━┓
0 ─╂→ b7 → ... → b0 ─╂─╂→   C    ┃
   ┗━━━━━━━━━━━━━━━━━┛ ┗━━━━━━━━━┛</pre> <p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See SRL r8</p> <h3>STOP</h3>
<p>Enter CPU very low power mode. Also used to switch between GBC double speed and normal speed CPU modes.</p>
<p>The exact behavior of this instruction is fragile and may interpret its second byte as a separate instruction (see <a href="https://gbdev.io/pandocs/Reducing_Power_Consumption.html#using-the-stop-instruction">the Pan Docs</a>), which is why rgbasm(1) allows explicitly specifying the second byte (<b>STOP</b> <var>n8</var>) to override the default of $00 (a <b>NOP</b> instruction).</p>
<p>Cycles: -</p>
<p>Bytes: 2</p>
<p>Flags: None affected.</p> <h3>SUB A,r8</h3>
<p>Subtract the value in <var>r8</var> from <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>1</dd> 
<dt><b>H</b></dt> 
<dd>Set if borrow from bit 4.</dd> 
<dt><b>C</b></dt> 
<dd>Set if borrow (i.e. if <var>r8</var> &gt; <b>A</b>).</dd>
</dl> <h3>SUB A,[HL]</h3>
<p>Subtract the byte pointed to by <b>HL</b> from <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See SUB A,r8</p> <h3>SUB A,n8</h3>
<p>Subtract the value <var>n8</var> from <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See SUB A,r8</p> <h3>SWAP r8</h3>
<p>Swap the upper 4 bits in register <var>r8</var> and the lower 4 ones.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>0</dd>
</dl> <h3>SWAP [HL]</h3>
<p>Swap the upper 4 bits in the byte pointed by <b>HL</b> and the lower 4 ones.</p>
<p>Cycles: 4</p>
<p>Bytes: 2</p>
<p>Flags: See SWAP r8</p> <h3>XOR A,r8</h3>
<p>Set <b>A</b> to the bitwise XOR between the value in <var>r8</var> and <b>A</b>.</p>
<p>Cycles: 1</p>
<p>Bytes: 1</p>
<p>Flags:</p>
<dl> 
<dt><b>Z</b></dt> 
<dd>Set if result is 0.</dd> 
<dt><b>N</b></dt> 
<dd>0</dd> 
<dt><b>H</b></dt> 
<dd>0</dd> 
<dt><b>C</b></dt> 
<dd>0</dd>
</dl> <h3>XOR A,[HL]</h3>
<p>Set <b>A</b> to the bitwise XOR between the byte pointed to by <b>HL</b> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 1</p>
<p>Flags: See XOR A,r8</p> <h3>XOR A,n8</h3>
<p>Set <b>A</b> to the bitwise XOR between the value <var>n8</var> and <b>A</b>.</p>
<p>Cycles: 2</p>
<p>Bytes: 2</p>
<p>Flags: See XOR A,r8</p> <h2>SEE ALSO</h2>
<p>rgbasm(1), rgblink(1), rgbfix(1), rgbgfx(1), rgbasm-old(5), rgbds(7)</p> <h2>HISTORY</h2>
<p>rgbasm(1) was originally written by Carsten Sørensen as part of the ASMotor package, and was later repackaged in RGBDS by Justin Lloyd. It is now maintained by a number of contributors at <a href="https://github.com/gbdev/rgbds">https://github.com/gbdev/rgbds</a>.</p>
