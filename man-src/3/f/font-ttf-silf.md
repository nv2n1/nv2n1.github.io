---
title: "Font::TTF::Silf(3)"
name: "font-ttf-silf"
section: "3"
letter: "f"
url: "/docs/linux/man/3-font-ttf-silf/"
description: "Font::TTF::Silf – The main Graphite table"
---

<p>Font::TTF::Silf – The main Graphite table</p> <h2>DESCRIPTION</h2>
<p>The Silf table holds the core of the Graphite rules for a font. A Silf table has potentially multiple silf subtables, although there is usually only one. Within a silf subtable, there are a number of passes which contain the actual finite state machines to match rules and the constraint and action code to be executed when a rule matches.</p> <h2>INSTANCE VARIABLES</h2>
<dl> 
<dt>Version</dt> 
<dd>Silf table format version</dd> 
<dt>Compiler</dt> 
<dd>Lowest compiler version necessary to fully support the semantics expressed in this Graphite description</dd> 
<dt>SILF</dt> 
<dd>An array of Silf subtables</dd>
</dl> <dl> 
<dt>maxGlyphID</dt> 
<dd>The maximum glyph id referenced including pseudo and non glyphs</dd> 
<dt>Ascent</dt> 
<dd>Extra ascent to be added to the font ascent.</dd> 
<dt>Descent</dt> 
<dd>Extra descent to be added to the font descent. Both values are assumed to be positive for a descender below the base line.</dd> 
<dt>substPass</dt> 
<dd>Pass index into PASS of the first substitution pass.</dd> 
<dt>posPass</dt> 
<dd>Pass index into PASS of the first positioning pass.</dd> 
<dt>justPass</dt> 
<dd>Pass index into PASS of the first justification pass.</dd> 
<dt>bidiPass</dt> 
<dd>Pass index of the pass before which the bidirectional processing pass will be executed. 0xFF indicates that there is no bidi pass to be executed.</dd> 
<dt>Flags</dt> 
<dd>A bitfield of flags:  <pre>    0 - Indicates there are line end contextual rules in one of the passes
    </pre> </dd> 
<dt>maxPreContext</dt> 
<dd>Maximum length of a context preceding a cross line boundary contextualisation.</dd> 
<dt>maxPostContext</dt> 
<dd>Maximum length of a context following a cross line boundary contextualsation.</dd> 
<dt>attrPseudo</dt> 
<dd>Glyph attribute for the actual glyph id associated with a pseudo glyph.</dd> 
<dt>attrBreakWeight</dt> 
<dd>Glyph attribute number of the attribute holding the default breakweight associated with a glyph.</dd> 
<dt>attrDirectionality</dt> 
<dd>Glyph attribute number of the attribute holding the default directionality value associated with a glyph.</dd> 
<dt>JUST</dt> 
<dd>The may be a number of justification levels each with their own property values. This points to an array of hashes, one for each justification level.</dd>
</dl> <dl> 
<dt>attrStretch</dt> 
<dd>Glyph attribute number for the amount of stretch allowed before this glyph.</dd> 
<dt>attrShrink</dt> 
<dd>Glyph attribute number for the amount of shrink allowed before this glyph.</dd> 
<dt>attrStep</dt> 
<dd>Glyph attribute number specifying the minimum granularity of actual spacing associated with this glyph at this level.</dd> 
<dt>attrWeight</dt> 
<dd>Glyph attribute number giving the weight associated with spreading space across a run of glyphs.</dd> 
<dt>runto</dt> 
<dd>Which level starts the next stage.</dd>
</dl> 
<dl> 
<dt>numLigComp</dt> 
<dd>Number of initial glyph attributes that represent ligature components</dd> 
<dt>numUserAttr</dt> 
<dd>Number of user defined slot attributes referenced. Tells the engine how much space to allocate to a slot for user attributes.</dd> 
<dt>maxCompPerLig</dt> 
<dd>Maximum number of components per ligature.</dd> 
<dt>direction</dt> 
<dd>Supported directions for this writing system</dd> 
<dt>CRIT_FEATURE</dt> 
<dd>Array of critical features.</dd> 
<dt>scripts</dt> 
<dd>Array of script tags that indicate which set of GDL rules to execute if there is more than one in a font.</dd> 
<dt>lbGID</dt> 
<dd>Glyph ID of the linebreak pseudo glyph.</dd> 
<dt>pseudos</dt> 
<dd>Hash of Unicode values to pseduo glyph ids.</dd> 
<dt>classes</dt> 
<dd>This is an array of classes, each of which is an array of glyph ids in class order.</dd> 
<dt>PASS</dt> 
<dd>The details of rules and actions are stored in passes. This value is an array of pass subobjects one for each pass.</dd>
</dl> <dl> 
<dt>flags</dt> 
<dd>This is a bitfield:  <pre>    0 - If true, this pass makes no change to the slot stream considered as a sequence of glyph ids.
        Only slot attributes are expected to change (for example during positioning).
    </pre> </dd> 
<dt>maxRuleLoop</dt> 
<dd>How many times the engine will allow rules to be tested and run without the engine advancing through the input slot stream.</dd> 
<dt>maxRuleContext</dt> 
<dd>Number of slots of input needed to run this pass.</dd> 
<dt>maxBackup</dt> 
<dd>Number of slots by which the following pass needs to trail this pass (i.e. the maximum this pass is allowed to back up).</dd> 
<dt>numRules</dt> 
<dd>Number of action code blocks, and so uncompressed rules, in this pass.</dd> 
<dt>numRows</dt> 
<dd>Number of rows in the finite state machine.</dd> 
<dt>numTransitional</dt> 
<dd>Number of rows in the finite state machine that are not final states. This specifies the number of rows in the fsm element.</dd> 
<dt>numSuccess</dt> 
<dd>Number of success states. A success state may also be a transitional state.</dd> 
<dt>numColumns</dt> 
<dd>Number of columns in the finite state machine.</dd> 
<dt>colmap</dt> 
<dd>A hash, indexed by glyphid, that gives the fsm column number associated with that glyphid. If not present, then the glyphid is not part of the fsm and will finish fsm processing if it occurs.</dd> 
<dt>rulemap</dt> 
<dd>An array of arrays, one for each success state. Each array holds a list of rule numbers associated with that state.</dd> 
<dt>minRulePreContext</dt> 
<dd>Minimum number of items in a rule's precontext.</dd> 
<dt>maxRulePreContext</dt> 
<dd>The maximum number of items in any rule's precontext.</dd> 
<dt>startStates</dt> 
<dd>Array of starting state numbers dependeing on the length of actual precontext. There are maxRulePreContext - minRulePreContext + 1 of these.</dd> 
<dt>ruleSortKeys</dt> 
<dd>An array of sort keys one for each rule giving the length of the rule including its precontext.</dd> 
<dt>rulePreContexts</dt> 
<dd>An array of precontext lengths for each rule.</dd> 
<dt>fsm</dt> 
<dd>A two dimensional array such that $p-&gt;{'fsm'}[$row][$col] gives the row of the next node to try in the fsm.</dd> 
<dt>passConstraintLen</dt> 
<dd>Length in bytes of the passConstraint code.</dd> 
<dt>passConstraintCode</dt> 
<dd>A byte string holding the pass constraint code.</dd> 
<dt>constraintCode</dt> 
<dd>An array of byte strings holding the constraint code for each rule.</dd> 
<dt>actionCode</dt> 
<dd>An array of byte strings holding the action code for each rule.</dd>
</dl>   <h3>@opcodes</h3>
<p>Each array holds the name of the opcode, the number of operand bytes and a string describing the operands. The characters in the string have the following meaning:</p>

<pre>    c - lsb of class id
    C - msb of class id
    f - feature index
    g - lsb of glyph attribute id
    G - msb of glyph attribute id
    l - lsb of a 32-bit extension to a 16-bit number
    L - msb of a 32-bit number
    m - glyph metric id
    n - lsb of a number
    N - msb of a 16-bit number
    o - offset (jump)
    s - slot reference
    S - slot attribute id
    v - variable number of following arguments
</pre> <h3>read</h3>
<p>Reads the Silf table into the internal data structure</p> <h3>out</h3>
<p>Outputs a Silf data structure to a font file in binary format</p> <h3>$t-&gt;<b>minsize()</b></h3>
<p>Returns the minimum size this table can be. If it is smaller than this, then the table must be bad and should be deleted or whatever.</p> <h2>AUTHOR</h2>
<p>Martin Hosken &lt;http://scripts.sil.org/FontUtils&gt;.</p> <h2>LICENSING</h2>
<p>Copyright (c) 1998-2016, SIL International (http://www.sil.org)</p>
<p>This module is released under the terms of the Artistic License 2.0. For details, see the full text of the license in the file LICENSE.</p>
