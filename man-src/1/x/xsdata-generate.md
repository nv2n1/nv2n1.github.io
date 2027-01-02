---
title: "xsdata-generate(1)"
name: "xsdata-generate"
section: "1"
letter: "x"
url: "/docs/linux/man/1-xsdata-generate/"
description: "xsdata-generate – Generate code from xsd, dtd, wsdl, xml and..."
---

<p>xsdata-generate – Generate code from xsd, dtd, wsdl, xml and...</p> <h2>SYNOPSIS</h2>
<pre><code>xsdata generate [OPTIONS] SOURCE</code></pre><h2>DESCRIPTION</h2>
<p>Generate code from xsd, dtd, wsdl, xml and json files.</p>
<p>The input source can be either a filepath, uri or a directory containing xml, json, xsd and wsdl files.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-r,</b> --recursive</dt> 
<dd>Search files recursively in the source directory</dd> 
<dt><b>-c,</b> --config TEXT</dt> 
<dd>Project configuration</dd> 
<dt><b>--cache</b></dt> 
<dd>Cache sources loading</dd> 
<dt><b>--debug</b></dt> 
<dd>Show debug messages</dd> 
<dt><b>--extensions</b> TEXT</dt> 
<dd>Comma-separated list of extensions to filter</dd> 
<dt><b>-p,</b> --package TEXT</dt> 
<dd>Target package [default: generated]</dd> 
<dt><b>-o,</b> --output [dataclasses]</dt> 
<dd>Output format name [default: dataclasses]</dd> 
<dt><b>--repr</b> / --no-repr</dt> 
<dd>Generate __repr__ method [default: True]</dd> 
<dt><b>--eq</b> / --no-eq</dt> 
<dd>Generate __eq__ method [default: True]</dd> 
<dt><b>--order</b> / --no-order</dt> 
<dd>Generate __lt__, __le__, __gt__, and __ge__ methods [default: False]</dd> 
<dt><b>--unsafe-hash</b> / --no-unsafe-hash</dt> 
<dd>Generate __hash__ method [default: False]</dd> 
<dt><b>--frozen</b> / --no-frozen</dt> 
<dd>Enable read only properties [default: False]</dd> 
<dt><b>--slots</b> / --no-slots</dt> 
<dd>Enable __slots__ [default: False]</dd> 
<dt><b>-ss,</b> --structure-style [filenames|namespaces|clusters|single-package|namespace-clusters]</dt> 
<dd>Output structure style [default: filenames]</dd> 
<dt><b>-ds,</b> --docstring-style [reStructuredText|NumPy|Google|Accessible|Blank]</dt> 
<dd>Docstring style [default: reStructuredText]</dd> 
<dt><b>--relative-imports</b> / --no-relative-imports</dt> 
<dd>Use relative imports [default: False]</dd> 
<dt><b>--compound-fields</b> / --no-compound-fields</dt> 
<dd>Use compound fields for repeatable elements [default: False]</dd> 
<dt><b>--wrapper-fields</b> / --no-wrapper-fields</dt> 
<dd>Generate wrapper fields [default: False]</dd> 
<dt><b>-mll,</b> --max-line-length INTEGER</dt> 
<dd>Adjust the maximum line length [default: 79]</dd> 
<dt><b>--generic-collections</b> / --no-generic-collections</dt> 
<dd>Use generic collections (Iterable, Mapping) [default: False]</dd> 
<dt><b>--unnest-classes</b> / --no-unnest-classes</dt> 
<dd>Move inner classes to upper level [default: False]</dd> 
<dt><b>--ignore-patterns</b> / --no-ignore-patterns</dt> 
<dd>Ignore pattern restrictions [default: False]</dd> 
<dt><b>--include-header</b> / --no-include-header</dt> 
<dd>Include a header with codegen information in the output [default: False]</dd>
</dl>
