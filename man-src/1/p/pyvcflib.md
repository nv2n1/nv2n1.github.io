---
title: "pyvcflib(1)"
name: "pyvcflib"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pyvcflib/"
description: "pyvcflib"
---

<h2>VCFLib Python FFI</h2>
<p>We are building up a Python FFI for vcflib using the brilliant Python pybind11 module. Mostly for (our) testing purposes, so we are not aiming for complete coverage. See below for adding new bindings.</p> <h3>Setting it up and example</h3>
<p>First import the module. It may require setting the PYTHONPATH to the shared library pyvcflib.cpython-39-x86_64-linux-gnu.so.</p>
<dl> 
 
<dd> <pre>env PYTHONPATH=./build python3 -c 'import pyvcflib'
    </pre> </dd>
</dl>
<p>in a GNU Guix shell you may prepend LD_LIBRARY_PATH to find GLIBC etc.</p>
<dl> 
 
<dd> <pre>LD_LIBRARY_PATH=$LIBRARY_PATH
    </pre> </dd>
</dl>
<p>Now you should be able to use the pyvcflib module. Let’s try with a VCF samples/10158243.vcf that has only one record:</p>
<dl> 
 
<dd> <pre>&gt;&gt;&gt; from pyvcflib import *
&gt;&gt;&gt; vcf = VariantCallFile()
&gt;&gt;&gt; vcf.openFile(&quot;../samples/10158243.vcf&quot;)
True
# ...    list(rec.name,rec.pos,rec.ref,rec.alt)
&gt;&gt;&gt; rec = Variant(vcf)
&gt;&gt;&gt; while (vcf.getNextVariant(rec)):
...    [rec.name,rec.pos,rec.ref]
['grch38#chr4', 10158243, 'ACCCCCACCCCCACC']
&gt;&gt;&gt; rec.alt[0]
'ACC'
&gt;&gt;&gt; rec.alleles
['ACCCCCACCCCCACC', 'ACC', 'AC', 'ACCCCCACCCCCAC', 'ACCCCCACC', 'ACA']
    </pre> </dd>
</dl>
<p>So the one input record shows it has a ref of `ACCCCCACCCCCACC' and six alt alleles [`ACCCCCACCCCCACC', `ACC', `AC', `ACCCCCACCCCCAC', `ACCCCCACC', `ACA'].</p>
<p>This works fine!</p> <h3>Masking genotypes</h3>
<p>With vcfwave’s allelic primitives, when two VCF records get combined, we need to combine the genotypes. This happens, for example, with vcfwave deletions.</p>
<p>When a deletion spans any SNPs from realignment we want to make sure the SNPs are masked for those deletions. I.e.</p>
<dl> 
 
<dd> <pre>6/28/2022, 4:21:44 PM - erikg:
if you have a deletion in hap 1
        .|0 or .|1
in hap 2
        0|. or 1|.
etc.
    </pre> </dd>
</dl>
<p>So, if we have input two variants at the same position with the first a DEL and the second a SNP the SNP genotypes need to be masked as</p>
<dl> 
 
<dd> <pre>&gt;&gt; deletion_mask_genotypes(['1|0', '0|0', '0|1', '1|1', '1|0', '1|0', '1|1'],
...                         ['0|0', '1|1', '1|0', '0|0', '1|0', '1|1', '1|1'])
                            ['0|0', '1|1', '1|0', '0|0', '.|0', '.|1', '.|.']
    </pre> </dd>
</dl>
<p>In the 5-7th column the deletion has the same genotype and gets masked.</p> <h3>Another example</h3>
<p>See realign.py for examples of using the FFI in the form of a python unit test. We used that to develop the vcfwave module.</p> <h3>Additional bindings</h3>
<p>It may be the case you want additional bindings that we have not included yet. See vcflib’s pythonffi.cpp for the existing bindings and Variant.h for the classes and accessors.</p>
