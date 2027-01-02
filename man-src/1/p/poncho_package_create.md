---
title: "poncho_package_create(1)"
name: "poncho_package_create"
section: "1"
letter: "p"
url: "/docs/linux/man/1-poncho_package_create/"
description: "poncho_package_create – command-line utility for creating a Conda virtual environment given a Python dependencies file"
---

<p><b>poncho_package_create</b> - command-line utility for creating a Conda virtual environment given a Python dependencies file</p>
 <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>Example Specification:
{
    &quot;conda&quot;: {
        &quot;channels&quot;: [
            &quot;conda-forge&quot;
        ],
        &quot;dependencies&quot;: [
            &quot;matplotlib=3.7.1=py311h38be061_0&quot;,
            &quot;numpy=1.24.2=py311h8e6699e_0&quot;,
            &quot;pip=23.0.1=pyhd8ed1ab_0&quot;,
            &quot;python=3.11.0=he550d4f_1_cpython&quot;,
            {
                &quot;pip&quot;: [
                    &quot;uproot==5.0.5&quot;
                ]
            }
        ]
    },
    &quot;git&quot;: {
                &quot;DATA_DIR&quot;: {
                        &quot;remote&quot;: &quot;http://.../repo.git&quot;,
                }
    },
    &quot;http&quot;: {
                &quot;REFERENCE_DB&quot;: {
                        &quot;type&quot;: &quot;file&quot;,
                        &quot;url&quot;: &quot;https://.../example.dat&quot;
                },
                &quot;TRAINING_DATASET&quot;: {
                        &quot;type&quot;: &quot;tar&quot;,
                        &quot;compression&quot;: &quot;gzip&quot;,
                        &quot;url&quot;: &quot;http://.../dataset.tar.gz&quot;
                }
    }
}</pre> </dd>
</dl><p>poncho_package_create [options] &lt;dependency-file&gt; &lt;&lt;output-path&gt;&gt;</p><h2>DESCRIPTION</h2>
<p><b>poncho_package_create</b> is a simple command-line utility that creates a local Conda environment from an input JSON dependency file. The command creates an environment tarball at output-path that can be sent to and run on different machines with the same architecture.</p>
<p>The dependency-file argument is the path (relative or absolute) to the a JSON specification file. The output-path argument specifies the path for the environment tarball that is created (should usually end in .tar.gz).</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> --conda-executable=<i>&lt;path&gt;</i></b></dt> 
<dd>Location of conda executable to use. If not given, mamba, $CONDA_EXE, conda, and microconda are tried, in that order.</dd> 
<dt><b> --no-microconda</b></dt> 
<dd>Do not try to download microconda if a conda executable is not found.</dd> 
<dt><b> -h,--help</b></dt> 
<dd>Show the help message.  </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLE</h2>
<p>poncho_package_create dependencies.json example_venv.tar.gz</p>
<p>This will create an example_venv.tar.gz environment tarball within the current working directory, which can then be exported to different machines for execution.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
