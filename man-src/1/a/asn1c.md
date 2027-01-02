---
title: "asn1c(1)"
name: "asn1c"
section: "1"
letter: "a"
url: "/docs/linux/man/1-asn1c/"
description: "asn1c – the ASN.1 Compiler"
---

<p>asn1c – the ASN.1 Compiler</p> <h2>SYNOPSIS</h2>
<p>asn1c [-E [-F] | -P | -R]</p><p>[-Sdir] [-X]</p><p>[-Wdebug-...] [-foption] [-gen-option] [-pdu={all|auto|Type}]</p><p>[-print-option]</p><p>input-filenames...</p><h2>DESCRIPTION</h2>
<p>asn1c compiles ASN.1 specifications into a set of target language (C/C++) encoders and decoders for BER, DER, PER, XER and other encoding rules.</p> <h2>OPTIONS</h2> <h3>Stage Selection Options</h3>
<dl> 
<dt>-E</dt> 
<dd>Run the parsing stage only. Print the reconstructed ASN.1 text.</dd> 
<dt>-F</dt> 
<dd>Used together with <b>-E</b>, instructs the compiler to stop after the ASN.1 syntax tree fixing stage and dump the reconstructed ASN.1 specification to the standard output.</dd> 
<dt>-P</dt> 
<dd>Dump the compiled output to the standard output instead of creating the target language files on disk.</dd> 
<dt>-R</dt> 
<dd>Restrict the compiler to generate only the ASN.1 tables, omitting the usual support code.</dd> 
<dt>-S <i>directory</i></dt> 
<dd>Use the specified directory with ASN.1 skeleton files.</dd> 
<dt>-X</dt> 
<dd>Generate an XML DTD schema for the specified ASN.1 files.</dd>
</dl> <h3>Warning Options</h3>
<dl> 
<dt>-Werror</dt> 
<dd>Treat warnings as errors; abort if any warning is produced.</dd> 
<dt>-Wdebug-lexer</dt> 
<dd>Enable lexer debugging during the ASN.1 parsing stage.</dd> 
<dt>-Wdebug-fixer</dt> 
<dd>Enable ASN.1 syntax tree fixer debugging during the fixing stage.</dd> 
<dt>-Wdebug-compiler</dt> 
<dd>Enable debugging during the actual compile time.</dd>
</dl> <h3>Language Options</h3>
<dl> 
<dt>-fbless-SIZE</dt> 
<dd>Allow SIZE() constraint for INTEGER, ENUMERATED, and other types for which this constraint is normally prohibited by the standard. This is a violation of ASN.1 standard, and the compiler may fail to produce a meaningful code.</dd> 
<dt>-fcompound-names</dt> 
<dd>Using this option prevents name collisions in the target source code by using complex names for target language structures. (Name collisions may occur if the ASN.1 module reuses the same identifiers in multiple contexts).</dd> 
<dt>-findirect-choice</dt> 
<dd>When generating code for a CHOICE type, compile the CHOICE members as indirect pointers instead of declaring them inline. Consider using this option together with <b>-fno-include-deps</b> to prevent circular references.</dd> 
<dt>-fincludes-quoted</dt> 
<dd>Refer to header files in #includes using <b>“</b>double<b>”</b> instead of <b>&lt;</b>angle<b>&gt;</b> quotes.</dd> 
<dt>-fknown-extern-type=<i>name</i></dt> 
<dd>Pretend the specified type is known. The compiler will assume the target language source files for the given type have been provided manually.</dd> 
<dt>-fline-refs</dt> 
<dd>Include ASN.1 module’s line numbers in generated code comments.</dd> 
<dt>-fno-constraints</dt> 
<dd>Do not generate ASN.1 subtype constraint checking code. This may make a shorter executable.</dd> 
<dt>-fno-include-deps</dt> 
<dd>Do not generate courtesy #include lines for non-critical type dependencies. Helps prevent namespace collisions.</dd> 
<dt>-funnamed-unions</dt> 
<dd>Enable unnamed unions in the definitions of target language’s structures.</dd> 
<dt>-fwide-types</dt> 
<dd>Use the unbounded size data types (INTEGER_t, ENUMERATED_t, REAL_t) by default, instead of using the native machine’s data types (long, double).</dd>
</dl> <h3>Codecs Generation Options</h3>
<dl> 
<dt>-gen-PER</dt> 
<dd>Generate the Packed Encoding Rules (PER) support code.</dd> 
<dt>-pdu={all|auto|<i>Type</i>}</dt> 
<dd>Create a PDU table for specified types, or discover Protocol Data Units automatically. In case of <b>-pdu=all</b>, all ASN.1 types defined in all modules will form a PDU table. In case of <b>-pdu=auto</b>, all types not referenced by any other type will form a PDU table. If <i>Type</i> is an ASN.1 type identifier, the identifier is added to the generated PDU table. The last form may be specified multiple times to add any number of PDUs.</dd>
</dl> <h3>Output Options</h3>
<dl> 
<dt>-print-constraints</dt> 
<dd>When <b>-EF</b> options are also specified, this option forces the compiler to explain its internal understanding of subtype constraints.</dd> 
<dt>-print-lines</dt> 
<dd>Generate “-- #line” comments in <b>-E</b> output.</dd>
</dl> <h2>SEE ALSO</h2>
<p>unber(1), enber(1).</p> <h2>AUTHORS</h2>
<p>Lev Walkin <a href="mailto:vlm@lionet.info">vlm@lionet.info</a>.</p>
