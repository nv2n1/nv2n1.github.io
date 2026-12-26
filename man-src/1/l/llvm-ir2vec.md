---
title: "llvm-ir2vec(1)"
name: "llvm-ir2vec"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-ir2vec/"
description: "llvm-ir2vec – IR2Vec and MIR2Vec Embedding Generation Tool"
---

<p>llvm-ir2vec – IR2Vec and MIR2Vec Embedding Generation Tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-ir2vec [subcommand] [options]</code></pre><h2>DESCRIPTION</h2>
<p><b>llvm-ir2vec</b> is a standalone command-line tool for IR2Vec and MIR2Vec. It generates embeddings for both LLVM IR and Machine IR (MIR) and supports triplet generation for vocabulary training.</p>
<p>The tool provides three main subcommands:</p> <dl> 
<dt>1.</dt> 
<dd><b>triplets</b>: Generates numeric triplets in train2id format for vocabulary training from LLVM IR.</dd> 
<dt>2.</dt> 
<dd><b>entities</b>: Generates entity mapping files (entity2id.txt) for vocabulary training.</dd> 
<dt>3.</dt> 
<dd><b>embeddings</b>: Generates IR2Vec or MIR2Vec embeddings using a trained vocabulary at different granularity levels (instruction, basic block, or function).</dd>
</dl><p>The tool supports two operation modes:</p> <ul> <li><b>LLVM IR mode</b> (<b>--mode=llvm</b>): Process LLVM IR bitcode files and generate IR2Vec embeddings</li> <li><b>Machine IR mode</b> (<b>--mode=mir</b>): Process Machine IR (.mir) files and generate MIR2Vec embeddings</li>
</ul><p>The tool is designed to facilitate machine learning applications that work with LLVM IR or Machine IR by converting them into numerical representations that can be used by ML models. The <i>triplets</i> subcommand generates numeric IDs directly instead of string triplets, streamlining the training data preparation workflow.</p>
<p><b>Note:</b></p> <p>For information about using IR2Vec and MIR2Vec programmatically within LLVM passes and the C++ API, see the IR2Vec Embeddings &lt;https://llvm.org/docs/MLGO.html#ir2vec-embeddings&gt; section in the MLGO documentation.</p><h2>OPERATION MODES</h2>
<p>The tool operates in two modes: <b>LLVM IR mode</b> and <b>Machine IR mode</b>. The mode is selected using the <b>--mode</b> option (default: <b>llvm</b>).</p>
<p>Triplet Generation and Entity Mapping Modes are used for preparing vocabulary and training data for knowledge graph embeddings. The Embedding Mode is used for generating embeddings from LLVM IR using a pre-trained vocabulary.</p>
<p>The Seed Embedding Vocabulary of IR2Vec is trained on a large corpus of LLVM IR by modeling the relationships between opcodes, types, and operands as a knowledge graph. For this purpose, Triplet Generation and Entity Mapping Modes generate triplets and entity mappings in the standard format used for knowledge graph embedding training (see &lt;&lt;https://github.com/thunlp/OpenKE/tree/OpenKE-PyTorch?tab=readme-ov-file#data-format&gt;&gt; for details).</p>
<p>See <i>llvm/utils/mlgo-utils/IR2Vec/generateTriplets.py</i> for more details on how these two modes are used to generate the triplets and entity mappings.</p> <h3>Triplet Generation</h3>
<p>With the <i>triplets</i> subcommand, <b>llvm-ir2vec</b> analyzes LLVM IR or Machine IR and extracts numeric triplets consisting of opcode IDs and operand IDs. These triplets are generated in the standard format used for knowledge graph embedding training. The tool outputs numeric IDs directly using the vocabulary mapping infrastructure, eliminating the need for string-to-ID preprocessing.</p>
<p>Usage for LLVM IR:</p> 
<pre>llvm-ir2vec triplets --mode=llvm input.bc -o triplets_train2id.txt
</pre>
<p>Usage for Machine IR:</p> 
<pre>llvm-ir2vec triplets --mode=mir input.mir -o triplets_train2id.txt
</pre>
<h3>Entity Mapping Generation</h3>
<p>With the <i>entities</i> subcommand, <b>llvm-ir2vec</b> generates the entity mappings supported by IR2Vec or MIR2Vec in the standard format used for knowledge graph embedding training. This subcommand outputs all supported entities with their corresponding numeric IDs.</p>
<p>For LLVM IR, entities include opcodes, types, and operands. For Machine IR, entities include machine opcodes, common operands, and register classes (both physical and virtual).</p>
<p>Usage for LLVM IR:</p> 
<pre>llvm-ir2vec entities --mode=llvm -o entity2id.txt
</pre>
<p>Usage for Machine IR:</p> 
<pre>llvm-ir2vec entities --mode=mir input.mir -o entity2id.txt
</pre>
<p><b>Note:</b></p> <p>For LLVM IR mode, the entity mapping is target-independent and does not require an input file. For Machine IR mode, an input .mir file is required to determine the target architecture, as entity mappings vary by target (different architectures have different instruction sets and register classes).</p><h3>Embedding Generation</h3>
<p>With the <i>embeddings</i> subcommand, <b>llvm-ir2vec</b> uses a pre-trained vocabulary to generate numerical embeddings for LLVM IR or Machine IR at different levels of granularity.</p>
<p>Example Usage for LLVM IR:</p> 
<pre>llvm-ir2vec embeddings --mode=llvm --ir2vec-vocab-path=vocab.json --ir2vec-kind=symbolic --level=func input.bc -o embeddings.txt
</pre>
<p>Example Usage for Machine IR:</p> 
<pre>llvm-ir2vec embeddings --mode=mir --mir2vec-vocab-path=vocab.json --level=func input.mir -o embeddings.txt
</pre>
<h2>OPTIONS</h2>
<p>Common options (applicable to both LLVM IR and Machine IR modes):</p> <dl> 
<dt><b>--mode=&lt;mode&gt;</b></dt> 
<dd>Specify the operation mode. Valid values are:</dd>
</dl> <ul> <li><b>llvm</b> - Process LLVM IR bitcode files (default)</li> <li><b>mir</b> - Process Machine IR (.mir) files</li>
</ul>
<dl> 
<dt><b>-o &lt;filename&gt;</b></dt> 
<dd>Specify the output filename. Use <b>-</b> to write to standard output (default).</dd>
</dl><dl> 
<dt><b>--help</b></dt> 
<dd>Print a summary of command line options.</dd>
</dl><p>Subcommand-specific options:</p>
<p><b>embeddings</b> subcommand:</p> <dl> 
<dt><b>&lt;input-file&gt;</b></dt> 
<dd>The input LLVM IR/bitcode file (.ll/.bc) or Machine IR file (.mir) to process. This positional argument is required for the <i>embeddings</i> subcommand.</dd>
</dl><dl> 
<dt><b>--level=&lt;level&gt;</b></dt> 
<dd>Specify the embedding generation level. Valid values are:</dd>
</dl> <ul> <li><b>inst</b> - Generate instruction-level embeddings</li> <li><b>bb</b> - Generate basic block-level embeddings</li> <li><b>func</b> - Generate function-level embeddings (default)</li>
</ul>
<dl> 
<dt><b>--function=&lt;name&gt;</b></dt> 
<dd>Process only the specified function instead of all functions in the module.</dd>
</dl><p><b>IR2Vec-specific options</b> (for <b>--mode=llvm</b>):</p> <dl> 
<dt><b>--ir2vec-kind=&lt;kind&gt;</b></dt> 
<dd>Specify the kind of IR2Vec embeddings to generate. Valid values are:</dd>
</dl> <ul> <li><b>symbolic</b> - Generate symbolic embeddings (default)</li> <li><b>flow-aware</b> - Generate flow-aware embeddings</li>
</ul>
<p>Flow-aware embeddings consider control flow relationships between instructions, while symbolic embeddings focus on the symbolic representation of instructions.</p><dl> 
<dt><b>--ir2vec-vocab-path=&lt;path&gt;</b></dt> 
<dd>Specify the path to the IR2Vec vocabulary file (required for LLVM IR embedding generation). The vocabulary file should be in JSON format and contain the trained vocabulary for embedding generation. See <i>llvm/lib/Analysis/models</i> for pre-trained vocabulary files.</dd>
</dl><dl> 
<dt><b>--ir2vec-opc-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for opcode embeddings (default: 1.0). This controls the relative importance of instruction opcodes in the final embedding.</dd>
</dl><dl> 
<dt><b>--ir2vec-type-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for type embeddings (default: 0.5). This controls the relative importance of type information in the final embedding.</dd>
</dl><dl> 
<dt><b>--ir2vec-arg-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for argument embeddings (default: 0.2). This controls the relative importance of operand information in the final embedding.</dd>
</dl><p><b>MIR2Vec-specific options</b> (for <b>--mode=mir</b>):</p> <dl> 
<dt><b>--mir2vec-vocab-path=&lt;path&gt;</b></dt> 
<dd>Specify the path to the MIR2Vec vocabulary file (required for Machine IR embedding generation). The vocabulary file should be in JSON format and contain the trained vocabulary for embedding generation.</dd>
</dl><dl> 
<dt><b>--mir2vec-kind=&lt;kind&gt;</b></dt> 
<dd>Specify the kind of MIR2Vec embeddings to generate. Valid values are:</dd>
</dl> <dl> 
<dt>•</dt> 
<dd><b>symbolic</b> - Generate symbolic embeddings (default)</dd>
</dl>
<dl> 
<dt><b>--mir2vec-opc-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for machine opcode embeddings (default: 1.0). This controls the relative importance of machine instruction opcodes in the final embedding.</dd>
</dl><dl> 
<dt><b>--mir2vec-common-operand-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for common operand embeddings (default: 1.0). This controls the relative importance of common operand types in the final embedding.</dd>
</dl><dl> 
<dt><b>--mir2vec-reg-operand-weight=&lt;weight&gt;</b></dt> 
<dd>Specify the weight for register operand embeddings (default: 1.0). This controls the relative importance of register operands in the final embedding.</dd>
</dl><p><b>triplets</b> subcommand:</p> <dl> 
<dt><b>&lt;input-file&gt;</b></dt> 
<dd>The input LLVM IR/bitcode file (.ll/.bc) or Machine IR file (.mir) to process. This positional argument is required for the <i>triplets</i> subcommand.</dd>
</dl><p><b>entities</b> subcommand:</p> <dl> 
<dt><b>&lt;input-file&gt;</b></dt> 
<dd>The input Machine IR file (.mir) to process. This positional argument is required for the <i>entities</i> subcommand when using <b>--mode=mir</b>, as the entity mappings are target-specific. For <b>--mode=llvm</b>, no input file is required as IR2Vec entity mappings are target-independent.</dd>
</dl><h2>OUTPUT FORMAT</h2> <h3>Triplet Mode Output</h3>
<p>In triplet mode, the output consists of numeric triplets in train2id format with metadata headers. The format includes:</p> 
<pre>MAX_RELATION=&lt;max_relation_count&gt;
&lt;head_entity_id&gt; &lt;tail_entity_id&gt; &lt;relation_id&gt;
&lt;head_entity_id&gt; &lt;tail_entity_id&gt; &lt;relation_id&gt;
...
</pre>
<p>Each line after the metadata header represents one instruction relationship, with numeric IDs for head entity, tail entity, and relation type. The metadata header (MAX_RELATION) indicates the maximum relation ID used.</p>
<p><b>Relation Types:</b></p> <dl> 
<dt><b>For LLVM IR (IR2Vec):</b></dt> 

</dl> <ul> <li><b>0</b> = Type relationship (instruction to its type)</li> <li><b>1</b> = Next relationship (sequential instructions)</li> <li><b>2+</b> = Argument relationships (Arg0, Arg1, Arg2, …)</li>
</ul>
<dl> 
<dt><b>For Machine IR (MIR2Vec):</b></dt> 

</dl> <ul> <li><b>0</b> = Next relationship (sequential instructions)</li> <li><b>1+</b> = Argument relationships (Arg0, Arg1, Arg2, …)</li>
</ul>
<p><b>Entity IDs:</b></p>
<p>For LLVM IR: Entity IDs represent opcodes, types, and operands as defined by the IR2Vec vocabulary.</p>
<p>For Machine IR: Entity IDs represent machine opcodes, common operands (immediate, frame index, etc.), physical register classes, and virtual register classes as defined by the MIR2Vec vocabulary. The entity layout is target-specific.</p> <h3>Entity Mode Output</h3>
<p>In entity mode, the output consists of entity mappings in the format:</p> 
<pre>&lt;total_entities&gt;
&lt;entity_string&gt;      &lt;numeric_id&gt;
&lt;entity_string&gt;      &lt;numeric_id&gt;
...
</pre>
<p>The first line contains the total number of entities, followed by one entity mapping per line with tab-separated entity string and numeric ID.</p>
<p>For LLVM IR, entities include instruction opcodes (e.g., “Add”, “Ret”), types (e.g., “INT”, “PTR”), and operand kinds.</p>
<p>For Machine IR, entities include machine opcodes (e.g., “COPY”, “ADD”), common operands (e.g., “Immediate”, “FrameIndex”), physical register classes (e.g., “PhyReg_GR32”), and virtual register classes (e.g., “VirtReg_GR32”).</p> <h3>Embedding Mode Output</h3>
<p>In embedding mode, the output format depends on the specified level:</p> <ul> <li><b>Function Level</b>: One embedding vector per function</li> <li><b>Basic Block Level</b>: One embedding vector per basic block, grouped by function</li> <li><b>Instruction Level</b>: One embedding vector per instruction, grouped by basic block and function</li>
</ul><p>Each embedding is represented as a floating point vector.</p> <h2>EXIT STATUS</h2>
<p><b>llvm-ir2vec</b> returns 0 on success, and a non-zero value on failure.</p>
<p>Common failure cases include:</p> <ul> <li>Invalid or missing input file</li> <li>Missing or invalid vocabulary file (in embedding mode)</li> <li>Specified function not found in the module</li> <li>Invalid command line options</li>
</ul><h2>SEE ALSO</h2>
<p>Machine Learning - Guided Optimization (MLGO) &lt;&gt;</p>
<p>For more information about the IR2Vec algorithm and approach, see: IR2Vec: LLVM IR Based Scalable Program Embeddings &lt;https://doi.org/10.1145/3418463&gt;.</p>
<p>For more information about the MIR2Vec algorithm and approach, see: RL4ReAl: Reinforcement Learning for Register Allocation &lt;https://doi.org/10.1145/3578360.3580273&gt;.</p> <h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
