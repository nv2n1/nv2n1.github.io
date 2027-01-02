---
title: "vcflib-api(1)"
name: "vcflib-api"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcflib-api/"
description: "vcflib-api"
---

<h2>VCFLib API</h2>
<p>This document describes the VCFLIB API as it is used by the vcflib modules and the python ffi. vcflib follows the VCF standard (http://samtools.github.io/hts-specs/VCFv4.1.pdf).</p>
<p>VCFLIB contains a lot of functionality, but the basis of going through a VCF file and fetching record (by record) information is straightforward and visible in all modules. A recent example can be found in vcfwave.</p> <h3>Open the VCF file</h3>
<dl> 
 
<dd> <pre>VariantCallFile variantFile;
if (optind &lt; argc) {
    string filename = argv[optind];
    variantFile.open(filename);
} else {
    variantFile.open(std::cin);
}
if (!variantFile.is_open()) {
    return 1;
}
    </pre> </dd>
</dl> <h3>Read records</h3>
<p>The following will parse the records and you can print out the first two fields with</p>
<dl> 
 
<dd> <pre>Variant var(variantFile);
while (variantFile.getNextVariant(var)) {
  cout &lt;&lt; var.sequenceName &lt;&lt; &quot; &quot; &lt;&lt; var.position &lt;&lt; endl;
}
    </pre> </dd>
</dl> <h3>Other fields</h3>
<p>In the file Variant.h (https://github.com/vcflib/vcflib/blob/master/src/Variant.h) the Variant class is defined with fields/accessors, such as</p>
<dl> 
 
<dd> <pre>    string sequenceName;
    long position;
    long zeroBasedPosition(void) const;
    string id;
    string ref;
    vector&lt;string&gt; alt;      // a list of all the alternate alleles present at this locus
    vector&lt;string&gt; alleles;  // a list all alleles (ref + alt) at this locus
    </pre> </dd>
</dl>
<p>See above read records example to parse a file. Some things to know are that info fields are split into fields with values in `info' and flags that are true in `infoFlags'. The order of info fields is not kept in the C++ map data structure so we have to keep track of order in an infoKeys vector.</p> <h3>Output a VCF record</h3>
<p>The default string outputter of the Variant class outputs a VCF record using the field that are defined:</p>
<dl> 
 
<dd> <pre>Variant var(variantFile);
while (variantFile.getNextVariant(var)) {
  cout &lt;&lt; var &lt;&lt; endl;
}
    </pre> </dd>
</dl>
<p>will output VCF.</p> <h3>Mirroring in the Python FFI</h3>
<p>The Python FFI follows this API though some accessors may be renamed. See pythonffi.cpp and pyvcflib.md.</p>
