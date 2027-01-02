---
title: "biom(1)"
name: "biom"
section: "1"
letter: "b"
url: "/docs/linux/man/1-biom/"
description: "biom – BIOM Documentation [image]"
---

<p>biom – BIOM Documentation [image]</p>
<p>The BIOM file format &lt;http://www.biom-format.org&gt; (canonically pronounced <i>biome</i>) is designed to be a general-use format for representing biological sample by observation contingency tables. BIOM is a recognized standard for the Earth Microbiome Project &lt;http://www.earthmicrobiome.org&gt; and is a Genomics Standards Consortium &lt;http://gensc.org/&gt; supported project.</p>
<p>The BIOM format &lt;http://www.biom-format.org&gt; is designed for general use in broad areas of comparative -omics. For example, in marker-gene surveys, the primary use of this format is to represent OTU tables: the observations in this case are OTUs and the matrix contains counts corresponding to the number of times each OTU is observed in each sample. With respect to metagenome data, this format would be used to represent metagenome tables: the observations in this case might correspond to SEED subsystems, and the matrix would contain counts corresponding to the number of times each subsystem is observed in each metagenome. Similarly, with respect to genome data, this format may be used to represent a set of genomes: the observations in this case again might correspond to SEED subsystems, and the counts would correspond to the number of times each subsystem is observed in each genome.</p>
<p>The BIOM project consists of the following components:</p> <ul> <li>definition of the BIOM file format &lt;./documentation/biom_format.html&gt;;</li> <li>command line interface (CLI) for working with BIOM files, including converting between file formats &lt;./documentation/biom_conversion.html&gt;, adding metadata to BIOM files &lt;./documentation/adding_metadata.html&gt;, and summarizing BIOM files &lt;./documentation/summarizing_biom_tables.html&gt; (run <b>biom</b> to see the full list of commands);</li> <li>application programming interface (API) for working with BIOM files in multiple programming languages (including Python and R).</li>
</ul><p>The <b>biom-format</b> package provides a command line interface and Python API for working with BIOM files. The rest of this site contains details about the BIOM file format (which is independent of the API) and the Python <b>biom-format</b> package. For more details about the R API, please see the bioconductor biomformat package &lt;https://bioconductor.org/packages/release/bioc/html/biomformat.html&gt;.</p> <ul> <li>QIIME &lt;http://www.qiime.org&gt;</li> <li>MG-RAST &lt;http://metagenomics.anl.gov&gt;</li> <li>PICRUSt &lt;http://picrust.github.io/picrust&gt;</li> <li>Mothur &lt;http://www.mothur.org/wiki/Make.biom&gt;</li> <li>phyloseq &lt;http://www.bioconductor.org/packages/release/bioc/html/phyloseq.html&gt;</li> <li>MEGAN &lt;http://ab.inf.uni-tuebingen.de/software/megan5/&gt;</li> <li>VAMPS &lt;http://vamps.mbl.edu/&gt;</li> <li>metagenomeSeq &lt;http://www.bioconductor.org/packages/release/bioc/html/metagenomeSeq.html&gt;</li> <li>Phinch &lt;http://phinch.org&gt;</li> <li>RDP Classifier &lt;https://github.com/rdpstaff/classifier&gt;</li> <li>USEARCH &lt;http://www.drive5.com/usearch/&gt;</li> <li>PhyloToAST &lt;http://phylotoast.org/&gt;</li> <li>EBI Metagenomics &lt;https://www.ebi.ac.uk/metagenomics&gt;</li> <li>GCModeller &lt;http://gcmodeller.org&gt;</li> <li>MetaPhlAn 2 &lt;http://segatalab.cibio.unitn.it/tools/metaphlan2/&gt;</li> <li>mia (TreeSummarizedExperiment; R/Bioconductor) &lt;http://microbiome.github.io/&gt;</li>
</ul><p>If you are using BIOM in your project, and would like your project to be listed, please submit a pull request &lt;https://github.com/biocore/biom-format/pulls&gt; to the BIOM project. More information on submitting pull requests can be found here &lt;https://help.github.com/articles/using-pull-requests&gt;.</p> <h2>BIOM DOCUMENTATION</h2>
<p>These pages provide format specifications and API information for the BIOM table objects.</p> <h3>The biom file format</h3>
<p>The BIOM project consists of two independent tools: the <i>biom-format</i> software package, which contains software tools for working with BIOM-formatted files and the tables they represent; and the BIOM file format. As of the 1.0.0 software version and the 1.0 file format version, the version of the software and the file format are independent of one another. Version specific documentation of the file formats can be found on the following pages.</p> <h3>The biom file format: Version 1.0</h3>
<p>The <b>biom</b> format is based on JSON &lt;http://www.json.org&gt; to provide the overall structure for the format. JSON is a widely supported format with native parsers available within many programming languages.</p>
<p>Required top-level fields:</p> 
<pre>id                  : &lt;string or null&gt; a field that can be used to id a table (or null)
format              : &lt;string&gt; The name and version of the current biom format
format_url          : &lt;url&gt; A string with a static URL providing format details
type                : &lt;string&gt; Table type (a controlled vocabulary)
                      Acceptable values:
                       &quot;OTU table&quot;
                       &quot;Pathway table&quot;
                       &quot;Function table&quot;
                       &quot;Ortholog table&quot;
                       &quot;Gene table&quot;
                       &quot;Metabolite table&quot;
                       &quot;Taxon table&quot;
generated_by        : &lt;string&gt; Package and revision that built the table
date                : &lt;datetime&gt; Date the table was built (ISO 8601 format)
rows                : &lt;list of objects&gt; An ORDERED list of obj describing the rows
                      (explained in detail below)
columns             : &lt;list of objects&gt; An ORDERED list of obj  describing the columns
                      (explained in detail below)
matrix_type         : &lt;string&gt; Type of matrix data representation (a controlled vocabulary)
                      Acceptable values:
                       &quot;sparse&quot; : only non-zero values are specified
                       &quot;dense&quot; : every element must be specified
matrix_element_type : Value type in matrix (a controlled vocabulary)
                      Acceptable values:
                       &quot;int&quot; : integer
                       &quot;float&quot; : floating point
                       &quot;unicode&quot; : unicode string
shape               : &lt;list of ints&gt;, the number of rows and number of columns in data
data                : &lt;list of lists&gt;, counts of observations by sample
                       if matrix_type is &quot;sparse&quot;, [[row, column, value],
                                                    [row, column, value],
                                                    ...]
                       if matrix_type is &quot;dense&quot;,  [[value, value, value, ...],
                                                    [value, value, value, ...],
                                                    ...]
</pre>
<p>Optional top-level fields:</p> 
<pre>comment             : &lt;string&gt; A free text field containing any information that you
                       feel is relevant (or just feel like sharing)
</pre>
<p>The rows value is an ORDERED list of objects where each object corresponds to a single row in the matrix. Each object can currently store arbitrary keys, although this might become restricted based on table type. Each object must provide, at the minimum:</p> 
<pre>id                  : &lt;string&gt; an arbitrary UNIQUE identifier
metadata            : &lt;an object or null&gt; A object containing key, value metadata pairs
</pre>
<p>The columns value is an ORDERED list of objects where each object corresponds to a single column in the matrix. Each object can currently store arbitrary keys, although this might become restricted based on table type. Each object must provide, at the minimum:</p> 
<pre>id                  : &lt;string&gt; an arbitrary UNIQUE identifier
metadata            : &lt;an object or null&gt; A object containing key, value metadata pairs
</pre>
<h3>Example biom files</h3>
<p>Below are examples of minimal and rich biom files in both sparse and dense formats. To decide which of these you should generate for new data types, see the section on Tips and FAQs regarding the BIOM file format.</p> <h3>Minimal sparse OTU table</h3> 
<pre>{
    &quot;id&quot;:null,
    &quot;format&quot;: &quot;1.0.0&quot;,
    &quot;format_url&quot;: &quot;http://biom-format.org&quot;,
    &quot;type&quot;: &quot;OTU table&quot;,
    &quot;generated_by&quot;: &quot;QIIME revision 1.4.0-dev&quot;,
    &quot;date&quot;: &quot;2011-12-19T19:00:00&quot;,
    &quot;rows&quot;:[
            {&quot;id&quot;:&quot;GG_OTU_1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_5&quot;, &quot;metadata&quot;:null}
        ],
    &quot;columns&quot;: [
            {&quot;id&quot;:&quot;Sample1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample5&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample6&quot;, &quot;metadata&quot;:null}
        ],
    &quot;matrix_type&quot;: &quot;sparse&quot;,
    &quot;matrix_element_type&quot;: &quot;int&quot;,
    &quot;shape&quot;: [5, 6],
    &quot;data&quot;:[[0,2,1],
            [1,0,5],
            [1,1,1],
            [1,3,2],
            [1,4,3],
            [1,5,1],
            [2,2,1],
            [2,3,4],
            [2,4,2],
            [3,0,2],
            [3,1,1],
            [3,2,1],
            [3,5,1],
            [4,1,1],
            [4,2,1]
           ]
}
</pre>
<h3>Minimal dense OTU table</h3> 
<pre>{
    &quot;id&quot;:null,
    &quot;format&quot;: &quot;Biological Observation Matrix 0.9.1-dev&quot;,
    &quot;format_url&quot;: &quot;http://biom-format.org/documentation/format_versions/biom-1.0.html&quot;,
    &quot;type&quot;: &quot;OTU table&quot;,
    &quot;generated_by&quot;: &quot;QIIME revision 1.4.0-dev&quot;,
    &quot;date&quot;: &quot;2011-12-19T19:00:00&quot;,
    &quot;rows&quot;:[
            {&quot;id&quot;:&quot;GG_OTU_1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_5&quot;, &quot;metadata&quot;:null}
        ],
    &quot;columns&quot;: [
            {&quot;id&quot;:&quot;Sample1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample5&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample6&quot;, &quot;metadata&quot;:null}
        ],
    &quot;matrix_type&quot;: &quot;dense&quot;,
    &quot;matrix_element_type&quot;: &quot;int&quot;,
    &quot;shape&quot;: [5,6],
    &quot;data&quot;:  [[0,0,1,0,0,0],
              [5,1,0,2,3,1],
              [0,0,1,4,2,0],
              [2,1,1,0,0,1],
              [0,1,1,0,0,0]]
}
</pre>
<h3>Rich sparse OTU table</h3> 
<pre>{
 &quot;id&quot;:null,
 &quot;format&quot;: &quot;Biological Observation Matrix 0.9.1-dev&quot;,
 &quot;format_url&quot;: &quot;http://biom-format.org/documentation/format_versions/biom-1.0.html&quot;,
 &quot;type&quot;: &quot;OTU table&quot;,
 &quot;generated_by&quot;: &quot;QIIME revision 1.4.0-dev&quot;,
 &quot;date&quot;: &quot;2011-12-19T19:00:00&quot;,
 &quot;rows&quot;:[
    {&quot;id&quot;:&quot;GG_OTU_1&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_2&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Cyanobacteria&quot;, &quot;c__Nostocophycideae&quot;, &quot;o__Nostocales&quot;, &quot;f__Nostocaceae&quot;, &quot;g__Dolichospermum&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_3&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Archaea&quot;, &quot;p__Euryarchaeota&quot;, &quot;c__Methanomicrobia&quot;, &quot;o__Methanosarcinales&quot;, &quot;f__Methanosarcinaceae&quot;, &quot;g__Methanosarcina&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_4&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Halanaerobiales&quot;, &quot;f__Halanaerobiaceae&quot;, &quot;g__Halanaerobium&quot;, &quot;s__Halanaerobiumsaccharolyticum&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_5&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}}
    ],
 &quot;columns&quot;:[
    {&quot;id&quot;:&quot;Sample1&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CGCTTATCGAGA&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample2&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CATACCAGTAGC&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample3&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCTACCTGT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample4&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCGGCCTGT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}},
    {&quot;id&quot;:&quot;Sample5&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCTACCAAT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}},
    {&quot;id&quot;:&quot;Sample6&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTAACTACCAAT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}}
            ],
 &quot;matrix_type&quot;: &quot;sparse&quot;,
 &quot;matrix_element_type&quot;: &quot;int&quot;,
 &quot;shape&quot;: [5, 6],
 &quot;data&quot;:[[0,2,1],
         [1,0,5],
         [1,1,1],
         [1,3,2],
         [1,4,3],
         [1,5,1],
         [2,2,1],
         [2,3,4],
         [2,5,2],
         [3,0,2],
         [3,1,1],
         [3,2,1],
         [3,5,1],
         [4,1,1],
         [4,2,1]
        ]
}
</pre>
<h3>Rich dense OTU table</h3> 
<pre>{
 &quot;id&quot;:null,
 &quot;format&quot;: &quot;Biological Observation Matrix 0.9.1-dev&quot;,
 &quot;format_url&quot;: &quot;http://biom-format.org/documentation/format_versions/biom-1.0.html&quot;,
 &quot;type&quot;: &quot;OTU table&quot;,
 &quot;generated_by&quot;: &quot;QIIME revision 1.4.0-dev&quot;,
 &quot;date&quot;: &quot;2011-12-19T19:00:00&quot;,
 &quot;rows&quot;:[
    {&quot;id&quot;:&quot;GG_OTU_1&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_2&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Cyanobacteria&quot;, &quot;c__Nostocophycideae&quot;, &quot;o__Nostocales&quot;, &quot;f__Nostocaceae&quot;, &quot;g__Dolichospermum&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_3&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Archaea&quot;, &quot;p__Euryarchaeota&quot;, &quot;c__Methanomicrobia&quot;, &quot;o__Methanosarcinales&quot;, &quot;f__Methanosarcinaceae&quot;, &quot;g__Methanosarcina&quot;, &quot;s__&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_4&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Halanaerobiales&quot;, &quot;f__Halanaerobiaceae&quot;, &quot;g__Halanaerobium&quot;, &quot;s__Halanaerobiumsaccharolyticum&quot;]}},
    {&quot;id&quot;:&quot;GG_OTU_5&quot;, &quot;metadata&quot;:{&quot;taxonomy&quot;:[&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}}
    ],
 &quot;columns&quot;:[
    {&quot;id&quot;:&quot;Sample1&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CGCTTATCGAGA&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample2&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CATACCAGTAGC&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample3&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCTACCTGT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;gut&quot;,
                             &quot;Description&quot;:&quot;human gut&quot;}},
    {&quot;id&quot;:&quot;Sample4&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCGGCCTGT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}},
    {&quot;id&quot;:&quot;Sample5&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTCTCTACCAAT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}},
    {&quot;id&quot;:&quot;Sample6&quot;, &quot;metadata&quot;:{
                             &quot;BarcodeSequence&quot;:&quot;CTAACTACCAAT&quot;,
                             &quot;LinkerPrimerSequence&quot;:&quot;CATGCTGCCTCCCGTAGGAGT&quot;,
                             &quot;BODY_SITE&quot;:&quot;skin&quot;,
                             &quot;Description&quot;:&quot;human skin&quot;}}
            ],
 &quot;matrix_type&quot;: &quot;dense&quot;,
 &quot;matrix_element_type&quot;: &quot;int&quot;,
 &quot;shape&quot;: [5,6],
 &quot;data&quot;:  [[0,0,1,0,0,0],
           [5,1,0,2,3,1],
           [0,0,1,4,2,0],
           [2,1,1,0,0,1],
           [0,1,1,0,0,0]]
}
</pre>
<h3>The biom file format: Version 2.0</h3>
<p>The <b>biom</b> format is based on HDF5 &lt;http://www.hdfgroup.org&gt; to provide the overall structure for the format. HDF5 is a widely supported binary format with native parsers available within many programming languages.</p>
<p>Required top-level attributes:</p> 
<pre>id                  : &lt;string or null&gt; a field that can be used to id a table (or null)
format              : &lt;string&gt; The name and version of the current biom format
format-url          : &lt;url&gt; A string with a static URL providing format details
type                : &lt;string&gt; Table type (a controlled vocabulary)
                      Acceptable values:
                       &quot;OTU table&quot;
                       &quot;Pathway table&quot;
                       &quot;Function table&quot;
                       &quot;Ortholog table&quot;
                       &quot;Gene table&quot;
                       &quot;Metabolite table&quot;
                       &quot;Taxon table&quot;
generated-by        : &lt;string&gt; Package and revision that built the table
creation-date       : &lt;datetime&gt; Date the table was built (ISO 8601 format)
nnz                 : &lt;int&gt; The number of non-zero elements in the table
shape               : &lt;list of ints&gt;, the number of rows and number of columns in data
</pre>
<p>Required groups:</p> 
<pre>observation/        : The HDF5 group that contains observation specific information and an observation oriented view of the data
observation/matrix  : The HDF5 group that contains matrix data oriented for observation-wise operations (e.g., in compressed sparse row format)
sample/             : The HDF5 group that contains sample specific information and a sample oriented data oriented view of the data
sample/matrix       : The HDF5 group that contains matrix data oriented for sample-wise operations (e.g., in compressed sparse column format)
</pre>
<p>Required datasets:</p> 
<pre>observation/ids            : &lt;string&gt; or &lt;variable length string&gt; A (N,) dataset of the observation IDs, where N is the total number of IDs
observation/matrix/data    : &lt;float64&gt; A (nnz,) dataset containing the actual matrix data
observation/matrix/indices : &lt;int32&gt; A (nnz,) dataset containing the column indices (e.g., maps into samples/ids)
observation/matrix/indptr  : &lt;int32&gt; A (M+1,) dataset containing the compressed row offsets
sample/ids                 : &lt;string&gt; or &lt;variable length string&gt; A (M,) dataset of the sample IDs, where M is the total number of IDs
sample/matrix/data         : &lt;float64&gt; A (nnz,) dataset containing the actual matrix data
sample/matrix/indices      : &lt;int32&gt; A (nnz,) dataset containing the row indices (e.g., maps into observation/ids)
sample/matrix/indptr       : &lt;int32&gt; A (N+1,) dataset containing the compressed column offsets
</pre>
<p>Optional datasets:</p> 
<pre>observation/metadata       : &lt;variable length string or null&gt; If specified, a (1,) dataset containing a JSON-string representation of the metadata
sample/metadata            : &lt;variable length string or null&gt; If specified, a (1,) dataset containing a JSON-string representation of the metadata
</pre>
<p>The metadata for each axis (observation and sample) are described with JSON. The required structure, if the metadata are specified, is a list of objects, where the list is in index order with respect to the axis (e.g, the object at element 0 corresponds to ID 0 for the given axis). Any metadata that corresponds to the ID, such as taxonomy, can be represented in the object. For instance, the following JSON string describes taxonomy for three IDs:</p>
<p>Metadata description:</p> 
<pre>[
    {&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}},
    {&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Cyanobacteria&quot;, &quot;c__Nostocophycideae&quot;, &quot;o__Nostocales&quot;, &quot;f__Nostocaceae&quot;, &quot;g__Dolichospermum&quot;, &quot;s__&quot;]}},
    {&quot;taxonomy&quot;: [&quot;k__Archaea&quot;, &quot;p__Euryarchaeota&quot;, &quot;c__Methanomicrobia&quot;, &quot;o__Methanosarcinales&quot;, &quot;f__Methanosarcinaceae&quot;, &quot;g__Methanosarcina&quot;, &quot;s__&quot;]}}
]
</pre>
<h3>Example biom files</h3>
<p>Below is an example of a rich biom file before binary compression into HDF5. Example binary files are located in the github repository &lt;https://github.com/biocore/biom-format/tree/master/examples&gt;.</p> <h3>BIOM 2.0 OTU table in the HDF5 data description langauge (DDL)</h3> 
<pre>HDF5 &quot;rich_sparse_otu_table_hdf5.biom&quot; {
GROUP &quot;/&quot; {
   ATTRIBUTE &quot;creation-date&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;2014-05-13T14:50:32.052446&quot;
      }
   }
   ATTRIBUTE &quot;format-url&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;http://biom-format.org&quot;
      }
   }
   ATTRIBUTE &quot;format-version&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SIMPLE { ( 2 ) / ( 2 ) }
      DATA {
      (0): 2, 0
      }
   }
   ATTRIBUTE &quot;generated-by&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;example&quot;
      }
   }
   ATTRIBUTE &quot;id&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;No Table ID&quot;
      }
   }
   ATTRIBUTE &quot;nnz&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SCALAR
      DATA {
      (0): 15
      }
   }
   ATTRIBUTE &quot;shape&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SIMPLE { ( 2 ) / ( 2 ) }
      DATA {
      (0): 5, 6
      }
   }
   ATTRIBUTE &quot;type&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;otu table&quot;
      }
   }
   GROUP &quot;observation&quot; {
      DATASET &quot;ids&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 5 ) / ( 5 ) }
         DATA {
         (0): &quot;GG_OTU_1&quot;, &quot;GG_OTU_2&quot;, &quot;GG_OTU_3&quot;, &quot;GG_OTU_4&quot;, &quot;GG_OTU_5&quot;
         }
      }
      GROUP &quot;matrix&quot; {
         DATASET &quot;data&quot; {
            DATATYPE  H5T_IEEE_F64LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 1, 5, 1, 2, 3, 1, 1, 4, 2, 2, 1, 1, 1, 1, 1
            }
         }
         DATASET &quot;indices&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 2, 0, 1, 3, 4, 5, 2, 3, 5, 0, 1, 2, 5, 1, 2
            }
         }
         DATASET &quot;indptr&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): 0, 1, 6, 9, 13, 15
            }
         }
      }
      DATASET &quot;metadata&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 1 ) / ( 1 ) }
         DATA {
         (0): &quot;[{&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}, {&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Cyanobacteria&quot;, &quot;c__Nostocophycideae&quot;, &quot;o__Nostocales&quot;, &quot;f__Nostocaceae&quot;, &quot;g__Dolichospermum&quot;, &quot;s__&quot;]}, {&quot;taxonomy&quot;: [&quot;k__Archaea&quot;, &quot;p__Euryarchaeota&quot;, &quot;c__Methanomicrobia&quot;, &quot;o__Methanosarcinales&quot;, &quot;f__Methanosarcinaceae&quot;, &quot;g__Methanosarcina&quot;, &quot;s__&quot;]}, {&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Halanaerobiales&quot;, &quot;f__Halanaerobiaceae&quot;, &quot;g__Halanaerobium&quot;, &quot;s__Halanaerobiumsaccharolyticum&quot;]}, {&quot;taxonomy&quot;: [&quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;, &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;, &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;]}]&quot;
         }
      }
   }
   GROUP &quot;sample&quot; {
      DATASET &quot;ids&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
         DATA {
         (0): &quot;Sample1&quot;, &quot;Sample2&quot;, &quot;Sample3&quot;, &quot;Sample4&quot;, &quot;Sample5&quot;,
         (5): &quot;Sample6&quot;
         }
      }
      GROUP &quot;matrix&quot; {
         DATASET &quot;data&quot; {
            DATATYPE  H5T_IEEE_F64LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 5, 2, 1, 1, 1, 1, 1, 1, 1, 2, 4, 3, 1, 2, 1
            }
         }
         DATASET &quot;indices&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 1, 3, 1, 3, 4, 0, 2, 3, 4, 1, 2, 1, 1, 2, 3
            }
         }
         DATASET &quot;indptr&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 7 ) / ( 7 ) }
            DATA {
            (0): 0, 2, 5, 9, 11, 12, 15
            }
         }
      }
      DATASET &quot;metadata&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 1 ) / ( 1 ) }
         DATA {
         (0): &quot;[{&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CGCTTATCGAGA&quot;, &quot;Description&quot;: &quot;human gut&quot;, &quot;BODY_SITE&quot;: &quot;gut&quot;}, {&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CATACCAGTAGC&quot;, &quot;Description&quot;: &quot;human gut&quot;, &quot;BODY_SITE&quot;: &quot;gut&quot;}, {&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CTCTCTACCTGT&quot;, &quot;Description&quot;: &quot;human gut&quot;, &quot;BODY_SITE&quot;: &quot;gut&quot;}, {&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CTCTCGGCCTGT&quot;, &quot;Description&quot;: &quot;human skin&quot;, &quot;BODY_SITE&quot;: &quot;skin&quot;}, {&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CTCTCTACCAAT&quot;, &quot;Description&quot;: &quot;human skin&quot;, &quot;BODY_SITE&quot;: &quot;skin&quot;}, {&quot;LinkerPrimerSequence&quot;: &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;BarcodeSequence&quot;: &quot;CTAACTACCAAT&quot;, &quot;Description&quot;: &quot;human skin&quot;, &quot;BODY_SITE&quot;: &quot;skin&quot;}]&quot;
         }
      }
   }
}
}
</pre>
<h3>The biom file format: Version 2.1</h3>
<p>The <b>biom</b> format is based on HDF5 &lt;http://www.hdfgroup.org&gt; to provide the overall structure for the format. HDF5 is a widely supported binary format with native parsers available within many programming languages.</p>
<p>Required top-level attributes:</p> 
<pre>id                   : &lt;string or null&gt; a field that can be used to id a table (or null)
type                 : &lt;string&gt; Table type (a controlled vocabulary)
                       Acceptable values:
                        &quot;OTU table&quot;
                        &quot;Pathway table&quot;
                        &quot;Function table&quot;
                        &quot;Ortholog table&quot;
                        &quot;Gene table&quot;
                        &quot;Metabolite table&quot;
                        &quot;Taxon table&quot;
format-url           : &lt;url&gt; A string with a static URL providing format details
format-version       : &lt;tuple&gt; The version of the current biom format, major and minor
generated-by         : &lt;string&gt; Package and revision that built the table
creation-date        : &lt;datetime&gt; Date the table was built (ISO 8601 format)
shape                : &lt;list of ints&gt;, the number of rows and number of columns in data
nnz                  : &lt;int&gt; The number of non-zero elements in the table
</pre>
<p>Required groups:</p> 
<pre>observation/               : The HDF5 group that contains observation specific information and an observation oriented view of the data
observation/matrix         : The HDF5 group that contains matrix data oriented for observation-wise operations (e.g., in compressed sparse row format)
observation/metadata       : The HDF5 group that contains observation specific metadata information
observation/group-metadata : The HDF5 group that contains observation specific group metadata information (e.g., phylogenetic tree)
sample/                    : The HDF5 group that contains sample specific information and a sample oriented data oriented view of the data
sample/matrix              : The HDF5 group that contains matrix data oriented for sample-wise operations (e.g., in compressed sparse column format)
sample/metadata            : The HDF5 group that contains sample specific metadata information
sample/group-metadata      : The HDF5 group that contains sample specific group metadata information (e.g., relationships between samples)
</pre>
<p>Required datasets:</p> 
<pre>observation/ids            : &lt;string&gt; or &lt;variable length string&gt; A (N,) dataset of the observation IDs, where N is the total number of IDs
observation/matrix/data    : &lt;float64&gt; A (nnz,) dataset containing the actual matrix data
observation/matrix/indices : &lt;int32&gt; A (nnz,) dataset containing the column indices (e.g., maps into samples/ids)
observation/matrix/indptr  : &lt;int32&gt; A (M+1,) dataset containing the compressed row offsets
sample/ids                 : &lt;string&gt; or &lt;variable length string&gt; A (M,) dataset of the sample IDs, where M is the total number of IDs
sample/matrix/data         : &lt;float64&gt; A (nnz,) dataset containing the actual matrix data
sample/matrix/indices      : &lt;int32&gt; A (nnz,) dataset containing the row indices (e.g., maps into observation/ids)
sample/matrix/indptr       : &lt;int32&gt; A (N+1,) dataset containing the compressed column offsets
</pre>
<p>Under the <b>observation/metadata</b> and <b>sample/metadata</b> groups, the user can specify an arbitrary number of datasets that represents a metadata category for that axis. The expected structure for each of these metadata datasets is a list of atomic type objects (int, float, str, ...) where the index order of the list corresponds to the index order of the relevant axis IDs. Special complex metadata fields have been defined, and they are stored in a specific way. Currently, the available special metadata fields are:</p> 
<pre>observation/metadata/taxonomy      : &lt;string&gt; or &lt;variable length string&gt; A (N, ?) dataset containing the taxonomy names assigned to the observation
observation/metadata/KEGG_Pathways : &lt;string&gt; or &lt;variable length string&gt; A (N, ?) dataset containing the KEGG Pathways assigned to the observation
observation/metadata/collapsed_ids : &lt;string&gt; or &lt;variable length string&gt; A (N, ?) dataset containing the observation ids of the original table that have been collapsed in the given observation
sample/metadata/collapsed_ids      : &lt;string&gt; or &lt;variable length string&gt; A (M, ?) dataset containing the sample ids of the original table that have been collapsed in the given sample
</pre>
<p>Under the <b>observation/group-metadata</b> and <b>sample/group-metadata</b> groups, the user can specify an arbitrary number of datasets that represents a relationship between the ids for that axis. The expected structure for each of these group metadata datasets is a single string or variable length string. Each of these datasets should have defined an attribute called <b>data_type</b>, which specifies how the string should be interpreted. One example of such group metadata dataset is <b>observation/group-metadata/phylogeny</b>, with the attribute <b>observation/group-metadata/phylogeny.attrs['data_type'] = &quot;newick&quot;</b>, which stores a single string with the newick format of the phylogenetic tree for the observations.</p> <h3>Example biom files</h3>
<p>Below is an example of a rich biom file before binary compression into HDF5. Example binary files are located in the github repository &lt;https://github.com/biocore/biom-format/tree/master/examples&gt;.</p> <h3>BIOM 2.1 OTU table in the HDF5 data description language (DDL)</h3> 
<pre>HDF5 &quot;examples/rich_sparse_otu_table_hdf5.biom&quot; {
GROUP &quot;/&quot; {
   ATTRIBUTE &quot;creation-date&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;2014-07-29T16:16:36.617320&quot;
      }
   }
   ATTRIBUTE &quot;format-url&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;http://biom-format.org&quot;
      }
   }
   ATTRIBUTE &quot;format-version&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SIMPLE { ( 2 ) / ( 2 ) }
      DATA {
      (0): 2, 1
      }
   }
   ATTRIBUTE &quot;generated-by&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;example&quot;
      }
   }
   ATTRIBUTE &quot;id&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;No Table ID&quot;
      }
   }
   ATTRIBUTE &quot;nnz&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SCALAR
      DATA {
      (0): 15
      }
   }
   ATTRIBUTE &quot;shape&quot; {
      DATATYPE  H5T_STD_I64LE
      DATASPACE  SIMPLE { ( 2 ) / ( 2 ) }
      DATA {
      (0): 5, 6
      }
   }
   ATTRIBUTE &quot;type&quot; {
      DATATYPE  H5T_STRING {
         STRSIZE H5T_VARIABLE;
         STRPAD H5T_STR_NULLTERM;
         CSET H5T_CSET_ASCII;
         CTYPE H5T_C_S1;
      }
      DATASPACE  SCALAR
      DATA {
      (0): &quot;otu table&quot;
      }
   }
   GROUP &quot;observation&quot; {
      GROUP &quot;group-metadata&quot; {
      }
      DATASET &quot;ids&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 5 ) / ( 5 ) }
         DATA {
         (0): &quot;GG_OTU_1&quot;, &quot;GG_OTU_2&quot;, &quot;GG_OTU_3&quot;, &quot;GG_OTU_4&quot;, &quot;GG_OTU_5&quot;
         }
      }
      GROUP &quot;matrix&quot; {
         DATASET &quot;data&quot; {
            DATATYPE  H5T_IEEE_F64LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 1, 5, 1, 2, 3, 1, 1, 4, 2, 2, 1, 1, 1, 1, 1
            }
         }
         DATASET &quot;indices&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 2, 0, 1, 3, 4, 5, 2, 3, 5, 0, 1, 2, 5, 1, 2
            }
         }
         DATASET &quot;indptr&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): 0, 1, 6, 9, 13, 15
            }
         }
      }
      GROUP &quot;metadata&quot; {
         DATASET &quot;taxonomy&quot; {
            DATATYPE  H5T_STRING {
               STRSIZE H5T_VARIABLE;
               STRPAD H5T_STR_NULLTERM;
               CSET H5T_CSET_ASCII;
               CTYPE H5T_C_S1;
            }
            DATASPACE  SIMPLE { ( 5, 7 ) / ( 5, 7 ) }
            DATA {
            (0,0): &quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;,
            (0,2): &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;,
            (0,4): &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;,
            (1,0): &quot;k__Bacteria&quot;, &quot;p__Cyanobacteria&quot;, &quot;c__Nostocophycideae&quot;,
            (1,3): &quot;o__Nostocales&quot;, &quot;f__Nostocaceae&quot;, &quot;g__Dolichospermum&quot;,
            (1,6): &quot;s__&quot;,
            (2,0): &quot;k__Archaea&quot;, &quot;p__Euryarchaeota&quot;, &quot;c__Methanomicrobia&quot;,
            (2,3): &quot;o__Methanosarcinales&quot;, &quot;f__Methanosarcinaceae&quot;,
            (2,5): &quot;g__Methanosarcina&quot;, &quot;s__&quot;,
            (3,0): &quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;,
            (3,3): &quot;o__Halanaerobiales&quot;, &quot;f__Halanaerobiaceae&quot;,
            (3,5): &quot;g__Halanaerobium&quot;, &quot;s__Halanaerobiumsaccharolyticum&quot;,
            (4,0): &quot;k__Bacteria&quot;, &quot;p__Proteobacteria&quot;,
            (4,2): &quot;c__Gammaproteobacteria&quot;, &quot;o__Enterobacteriales&quot;,
            (4,4): &quot;f__Enterobacteriaceae&quot;, &quot;g__Escherichia&quot;, &quot;s__&quot;
            }
         }
      }
   }
   GROUP &quot;sample&quot; {
      GROUP &quot;group-metadata&quot; {
      }
      DATASET &quot;ids&quot; {
         DATATYPE  H5T_STRING {
            STRSIZE H5T_VARIABLE;
            STRPAD H5T_STR_NULLTERM;
            CSET H5T_CSET_ASCII;
            CTYPE H5T_C_S1;
         }
         DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
         DATA {
         (0): &quot;Sample1&quot;, &quot;Sample2&quot;, &quot;Sample3&quot;, &quot;Sample4&quot;, &quot;Sample5&quot;,
         (5): &quot;Sample6&quot;
         }
      }
      GROUP &quot;matrix&quot; {
         DATASET &quot;data&quot; {
            DATATYPE  H5T_IEEE_F64LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 5, 2, 1, 1, 1, 1, 1, 1, 1, 2, 4, 3, 1, 2, 1
            }
         }
         DATASET &quot;indices&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 15 ) / ( 15 ) }
            DATA {
            (0): 1, 3, 1, 3, 4, 0, 2, 3, 4, 1, 2, 1, 1, 2, 3
            }
         }
         DATASET &quot;indptr&quot; {
            DATATYPE  H5T_STD_I32LE
            DATASPACE  SIMPLE { ( 7 ) / ( 7 ) }
            DATA {
            (0): 0, 2, 5, 9, 11, 12, 15
            }
         }
      }
      GROUP &quot;metadata&quot; {
         DATASET &quot;BODY_SITE&quot; {
            DATATYPE  H5T_STRING {
               STRSIZE H5T_VARIABLE;
               STRPAD H5T_STR_NULLTERM;
               CSET H5T_CSET_UTF8;
               CTYPE H5T_C_S1;
            }
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): &quot;gut&quot;, &quot;gut&quot;, &quot;gut&quot;, &quot;skin&quot;, &quot;skin&quot;, &quot;skin&quot;
            }
         }
         DATASET &quot;BarcodeSequence&quot; {
            DATATYPE  H5T_STRING {
               STRSIZE H5T_VARIABLE;
               STRPAD H5T_STR_NULLTERM;
               CSET H5T_CSET_UTF8;
               CTYPE H5T_C_S1;
            }
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): &quot;CGCTTATCGAGA&quot;, &quot;CATACCAGTAGC&quot;, &quot;CTCTCTACCTGT&quot;,
            (3): &quot;CTCTCGGCCTGT&quot;, &quot;CTCTCTACCAAT&quot;, &quot;CTAACTACCAAT&quot;
            }
         }
         DATASET &quot;Description&quot; {
            DATATYPE  H5T_STRING {
               STRSIZE H5T_VARIABLE;
               STRPAD H5T_STR_NULLTERM;
               CSET H5T_CSET_UTF8;
               CTYPE H5T_C_S1;
            }
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): &quot;human gut&quot;, &quot;human gut&quot;, &quot;human gut&quot;, &quot;human skin&quot;,
            (4): &quot;human skin&quot;, &quot;human skin&quot;
            }
         }
         DATASET &quot;LinkerPrimerSequence&quot; {
            DATATYPE  H5T_STRING {
               STRSIZE H5T_VARIABLE;
               STRPAD H5T_STR_NULLTERM;
               CSET H5T_CSET_UTF8;
               CTYPE H5T_C_S1;
            }
            DATASPACE  SIMPLE { ( 6 ) / ( 6 ) }
            DATA {
            (0): &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;CATGCTGCCTCCCGTAGGAGT&quot;,
            (2): &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;CATGCTGCCTCCCGTAGGAGT&quot;,
            (4): &quot;CATGCTGCCTCCCGTAGGAGT&quot;, &quot;CATGCTGCCTCCCGTAGGAGT&quot;
            }
         }
      }
   }
}
}
</pre>
<p>Release versions contain three integers in the following format: <b>major-version.minor-version.micro-version</b>. When <b>-dev</b> is appended to the end of a version string that indicates a development (or between-release version). For example, <b>1.0.0-dev</b> would refer to the development version following the 1.0.0 release.</p> <h3>Tips and FAQs regarding the BIOM file format</h3> <h3>Motivation for the BIOM format</h3>
<p>The BIOM format was motivated by several goals. First, to facilitate efficient handling and storage of large, sparse biological contingency tables; second, to support encapsulation of core study data (contingency table data and sample/observation metadata) in a single file; and third, to facilitate the use of these tables between tools that support this format (e.g., passing of data between QIIME &lt;http://www.qiime.org&gt;, MG-RAST &lt;http://metagenomics.anl.gov&gt;, and VAMPS &lt;http://vamps.mbl.edu/&gt;.).</p> <h3>Efficient handling and storage of very large tables</h3>
<p>In QIIME &lt;http://www.qiime.org&gt;, we began hitting limitations with OTU table objects when working with thousands of samples and hundreds of thousands of OTUs. In the near future we expect that we'll be dealing with hundreds of thousands of samples in single analyses.</p>
<p>The OTU table format up to QIIME 1.4.0 involved a dense matrix: if an OTU was not observed in a given sample, that would be indicated with a zero. We now primarily represent OTU tables in a sparse format: if an OTU is not observed in a sample, there is no count for that OTU. The two ways of representing this data are exemplified here.</p>
<p>A dense representation of an OTU table:</p> 
<pre>OTU ID PC.354  PC.355  PC.356
OTU0   0   0   4
OTU1   6   0   0
OTU2   1   0   7
OTU3   0   0   3
</pre>
<p>A sparse representation of an OTU table:</p> 
<pre>PC.354 OTU1 6
PC.354 OTU2 1
PC.356 OTU0 4
PC.356 OTU2 7
PC.356 OTU3 3
</pre>
<p>OTU table data tends to be sparse (e.g., greater than 90% of counts are zero, and frequently as many as 99% of counts are zero) in which case the latter format is more convenient to work with as it has a smaller memory footprint. In biom-format 1.0.0, both of these representations are supported in the biom-format project via dense and sparse Table types. In biom-format 2.x, only sparse is supported as in practice, dense was not useful especially with improved study designs that utilize increasing numbers of samples.</p> <h3>Encapsulation of core study data (OTU table data and sample/OTU metadata) in a single file</h3>
<p>Formats, such as JSON and HDF5, made more efficient storage of highly sparse data and allowed for storage of arbitrary amounts of sample and OTU metadata in a single file. Sample metadata corresponds to what is generally found in QIIME mapping files. At this stage inclusion of this information in the OTU table file is optional, but it may be useful for sharing these files with other QIIME users and for publishing or archiving results of analyses. OTU metadata (generally a taxonomic assignment for an OTU) is also optional. In contrast to the previous OTU table format, you can now store more than one OTU metadata value in this field, so for example you can score taxonomic assignments based on two different taxonomic assignment approaches.</p> <h3>Facilitating the use of tables between tools that support this format</h3>
<p>Different tools, such as QIIME &lt;http://www.qiime.org&gt;, MG-RAST &lt;http://metagenomics.anl.gov&gt;, and VAMPS &lt;http://vamps.mbl.edu/&gt; work with similar data structures that represent different types of data. An example of this is a <i>metagenome</i> table that could be generated by MG-RAST (where for example, columns are metagenomes and rows are functional categories). Exporting this data from MG-RAST in a suitable format will allow for the application of many of the QIIME tools to this data (such as generation of alpha rarefaction plots or beta diversity ordination plots). This new format is far more general than previous formats, so will support adoption by groups working with different data types and is already being integrated to support transfer of data between QIIME &lt;http://www.qiime.org&gt;, MG-RAST &lt;http://metagenomics.anl.gov&gt;, and VAMPS &lt;http://vamps.mbl.edu/&gt;.</p> <h3>File extension</h3>
<p>We recommend that BIOM files use the <b>.biom</b> extension.</p> <h3>Quick start</h3>
<p>BIOM has an example table and two methods for reading in <i>Table</i> objects that are immediately available at the package level.</p> <h3>Functions</h3>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>load_table</b>(f)</td> <td>Load a <i>Table</i> from a path</td> </tr>
</table> <h3>biom.load_table</h3> <dl> 
<dt><b>biom.load_table(f)</b></dt> 
<dd>Load a <i>Table</i> from a path</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>f</b> (str or file-like object)</dt> 
<dd>The entity to parse</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 

</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>IOError</b></dt> 
<dd>If the path does not exist</dd> 
<dt><b>TypeError</b></dt> 
<dd>If the data in the path does not appear to be a BIOM table</dd>
</dl>
<p>Examples</p>
<p>Parse a table from a path. BIOM will attempt to determine if the fhe file is either in TSV, HDF5, JSON, gzip'd JSON or gzip'd TSV and parse accordingly:</p>

<pre>&gt;&gt;&gt; from biom import load_table
&gt;&gt;&gt; table = load_table('path/to/table.biom')
</pre><h3>Examples</h3>
<p>Load an example table:</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; print(example_table)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 1.0 2.0
O2  3.0 4.0 5.0
</pre>
<p>Parse a table from an open file object:</p>

<pre>&gt;&gt;&gt; from biom import parse_table
&gt;&gt;&gt; with open('path/to/table.biom') as f:
...     table = parse_table(f)
</pre>
<p>Parse a table from a path. BIOM will attempt to determine if the file is either in TSV, HDF5, JSON, gzip'd JSON or gzip'd TSV and parse accordingly:</p>

<pre>&gt;&gt;&gt; from biom import load_table
&gt;&gt;&gt; table = load_table('path/to/table.biom')
</pre> <h3>BIOM Table (<b>biom.table</b>)</h3>
<p>The biom-format project provides rich <b>Table</b> objects to support use of the BIOM file format. The objects encapsulate matrix data (such as OTU counts) and abstract the interaction away from the programmer.</p> <h3>Classes</h3>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>Table</b>(data, observation_ids, sample_ids[, ...])</td> <td>The (canonically pronounced 'teh') Table.</td> </tr>
</table> <h3>biom.table.Table</h3> <dl> 
<dt><b>class biom.table.Table(data, observation_ids, sample_ids, observation_metadata=None, sample_metadata=None, table_id=None, type=None, create_date=None, generated_by=None, observation_group_metadata=None, sample_group_metadata=None, validate=True, observation_index=None, sample_index=None, **kwargs)</b></dt> 
<dd>The (canonically pronounced 'teh') Table. <p>Give in to the power of the Table!</p> <p>Creates an in-memory representation of a BIOM file. BIOM version 1.0 is based on JSON to provide the overall structure for the format while versions 2.0 and 2.1 are based on HDF5. For more information see [1] and [2]</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>data</b> (array_like)</dt> 
<dd>An (N,M) sample by observation matrix represented as one of these types: * An 1-dimensional array of values * An n-dimensional array of values * An empty list * A list of numpy arrays * A list of dict * A list of sparse matrices * A dictionary of values * A list of lists * A sparse matrix of values</dd> 
<dt><b>observation_ids</b> (array_like of str)</dt> 
<dd>A (N,) dataset of the observation IDs, where N is the total number of IDs</dd> 
<dt><b>sample_ids</b> (array_like of str)</dt> 
<dd>A (M,) dataset of the sample IDs, where M is the total number of IDs</dd> 
<dt><b>observation_metadata</b> (list of dicts, optional)</dt> 
<dd>per observation dictionary of annotations where every key represents a metadata field that contains specific metadata information, ie taxonomy, KEGG pathway, etc</dd> 
<dt><b>sample_metadata</b> (array_like of dicts, optional)</dt> 
<dd>per sample dictionary of annotations where every key represents a metadata field that contains sample specific metadata information, ie</dd> 
<dt><b>table_id</b> (str, optional)</dt> 
<dd>A field that can be used to identify the table</dd> 
<dt><b>type</b> (str, see notes)</dt> 
<dd>The type of table represented</dd> 
<dt><b>create_date</b> (str, optional)</dt> 
<dd>Date that this table was built</dd> 
<dt><b>generated_by</b> (str, optional)</dt> 
<dd>Individual who built the table</dd> 
<dt><b>observation_group_metadata</b> (list, optional)</dt> 
<dd>group that contains observation specific group metadata information (e.g., phylogenetic tree)</dd> 
<dt><b>sample_group_metadata</b> (list, optional)</dt> 
<dd>group that contains sample specific group metadata information (e.g., relationships between samples)</dd>
</dl>
<dl> 
<dt><b>Attributes</b></dt> 

</dl> <dl> 
<dt><b><b>shape</b></b></dt> 
<dd>The shape of the underlying contingency matrix</dd> 
<dt><b><b>dtype</b></b></dt> 
<dd>The type of the objects in the underlying contingency matrix</dd> 
<dt><b><b>nnz</b></b></dt> 
<dd>Number of non-zero elements of the underlying contingency matrix</dd> 
<dt><b><b>matrix_data</b></b></dt> 
<dd>The sparse matrix object</dd> 
<dt><b>type</b></dt> 
 
<dt><b>table_id</b></dt> 
 
<dt><b>create_date</b></dt> 
 
<dt><b>generated_by</b></dt> 
 
<dt><b>format_version</b></dt> 

</dl>
<p>Methods</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>add_group_metadata</b>(group_md[, axis])</td> <td>Take a dict of group metadata and add it to an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>add_metadata</b>(md[, axis])</td> <td>Take a dict of metadata and add it to an axis.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>align_to</b>(other[, axis])</td> <td>Align self to other over a requested axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>align_to_dataframe</b>(metadata[, axis])</td> <td>Aligns dataframe against biom table, only keeping common ids.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>align_tree</b>(tree[, axis])</td> <td>Aligns biom table against tree, only keeping common ids.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>collapse</b>(f[, collapse_f, norm, ...])</td> <td>Collapse partitions in a table by metadata or by IDs</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>concat</b>(others[, axis])</td> <td>Concatenate tables if axis is disjoint</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>copy</b>()</td> <td>Returns a copy of the table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>data</b>(id[, axis, dense])</td> <td>Returns data associated with an <i>id</i></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>del_metadata</b>([keys, axis])</td> <td>Remove metadata from an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>delimited_self</b>([delim, header_key, ...])</td> <td>Return self as a string in a delimited form</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>descriptive_equality</b>(other)</td> <td>For use in testing, describe how the tables are not equal</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>exists</b>(id[, axis])</td> <td>Returns whether id exists in axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>filter</b>(ids_to_keep[, axis, invert, inplace])</td> <td>Filter a table based on a function or iterable.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>from_adjacency</b>(lines)</td> <td>Parse an adjacency format into BIOM</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>from_hdf5</b>(h5grp[, ids, axis, parse_fs, ...])</td> <td>Parse an HDF5 formatted BIOM table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>from_json</b>(json_table[, data_pump, ...])</td> <td>Parse a biom otu table type</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>from_tsv</b>(lines, obs_mapping, sample_mapping, ...)</td> <td>Parse a tab separated (observation x sample) formatted BIOM table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>get_table_density</b>()</td> <td>Returns the fraction of nonzero elements in the table.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>get_value_by_ids</b>(obs_id, samp_id)</td> <td>Return value in the matrix corresponding to <b>(obs_id, samp_id)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>group_metadata</b>([axis])</td> <td>Return the group metadata of the given axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>head</b>([n, m])</td> <td>Get the first n rows and m columns from self</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ids</b>([axis])</td> <td>Return the ids along the given axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>index</b>(id, axis)</td> <td>Return the index of the identified sample/observation.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>is_empty</b>()</td> <td>Check whether the table is empty</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>iter</b>([dense, axis])</td> <td>Yields <b>(value, id, metadata)</b></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>iter_data</b>([dense, axis])</td> <td>Yields axis values</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>iter_pairwise</b>([dense, axis, tri, diag])</td> <td>Pairwise iteration over self</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>length</b>([axis])</td> <td>Return the length of an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>max</b>([axis])</td> <td>Get the maximum nonzero value over an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>merge</b>(other[, sample, observation, ...])</td> <td>Merge two tables together</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>metadata</b>([id, axis])</td> <td>Return the metadata of the identified sample/observation.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>metadata_to_dataframe</b>(axis)</td> <td>Convert axis metadata to a Pandas DataFrame</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>min</b>([axis])</td> <td>Get the minimum nonzero value over an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nonzero</b>()</td> <td>Yields locations of nonzero elements within the data matrix</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>nonzero_counts</b>(axis[, binary])</td> <td>Get nonzero summaries about an axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>norm</b>([axis, inplace])</td> <td>Normalize in place sample values by an observation, or vice versa.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>pa</b>([inplace])</td> <td>Convert the table to presence/absence data</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>partition</b>(f[, axis, remove_empty, ignore_none])</td> <td>Yields partitions</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>rankdata</b>([axis, inplace, method])</td> <td>Convert values to rank abundances from smallest to largest</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>reduce</b>(f, axis)</td> <td>Reduce over axis using function <i>f</i></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>remove_empty</b>([axis, inplace])</td> <td>Remove empty samples or observations from the table</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sort</b>([sort_f, axis])</td> <td>Return a table sorted along axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sort_order</b>(order[, axis])</td> <td>Return a new table with <i>axis</i> in <i>order</i></td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>subsample</b>(n[, axis, by_id, ...])</td> <td>Randomly subsample without replacement.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>sum</b>([axis])</td> <td>Returns the sum by axis</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>to_anndata</b>([dense, dtype, transpose])</td> <td>Convert Table to AnnData format</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>to_dataframe</b>([dense])</td> <td>Convert matrix data to a Pandas SparseDataFrame or DataFrame</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>to_hdf5</b>(h5grp, generated_by[, compress, ...])</td> <td>Store CSC and CSR in place</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>to_json</b>(generated_by[, direct_io, creation_date])</td> <td>Returns a JSON string representing the table in BIOM format.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>to_tsv</b>([header_key, header_value, ...])</td> <td>Return self as a string in tab delimited form</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>transform</b>(f[, axis, inplace])</td> <td>Iterate over <i>axis</i>, applying a function <i>f</i> to each vector.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>transpose</b>()</td> <td>Transpose the contingency table</td> </tr> <tr> <td style="border-right-style: solid;"><b>update_ids</b>(id_map[, axis, strict, inplace])</td> <td>Update the ids along the given axis.</td> </tr>
</table> <h3>biom.table.Table.add_group_metadata</h3> <dl> 
<dt><b>Table.add_group_metadata(group_md, axis='sample')</b></dt> 
<dd>Take a dict of group metadata and add it to an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>group_md</b> (dict of tuples)</dt> 
<dd><i>group_md</i> should be of the form <b>{category: (data type, value)</b></dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<h3>biom.table.Table.add_metadata</h3> <dl> 
<dt><b>Table.add_metadata(md, axis='sample')</b></dt> 
<dd>Take a dict of metadata and add it to an axis.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>md</b> (dict of dict)</dt> 
<dd><i>md</i> should be of the form <b>{id: {dict_of_metadata}}</b></dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on</dd>
</dl>
<h3>biom.table.Table.align_to</h3> <dl> 
<dt><b>Table.align_to(other, axis='detect')</b></dt> 
<dd>Align self to other over a requested axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>other</b> (biom.Table)</dt> 
<dd>The table to align too</dd> 
<dt><b>axis</b> (str, optional, {sample, observation, both, detect})</dt> 
<dd>If 'sample' or 'observation', align to that axis. If 'both', align both axes. If 'detect', align what can be aligned.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>DisjointIDError</b></dt> 
<dd>If the requested axis can't be aligned.</dd> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If an unrecognized axis is specified.</dd>
</dl>
<p>Examples</p>
<p>Align one table to another, for instance a table of 16S data to a table of metagenomic data. In this example, we're aligning the samples of the two tables.</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; amplicon = Table(np.array([[0, 1, 2], [3, 4, 5]]),
...                  ['Ecoli', 'Staphylococcus'],
...                  ['S1', 'S2', 'S3'])
&gt;&gt;&gt; metag = Table(np.array([[6, 7, 8], [9, 10, 11]]),
...               ['geneA', 'geneB'],
...               ['S3', 'S2', 'S1'])
&gt;&gt;&gt; amplicon = amplicon.align_to(metag)
&gt;&gt;&gt; print(amplicon)
# Constructed from biom file
#OTU ID S3      S2      S1
Ecoli   2.0     1.0     0.0
Staphylococcus  5.0     4.0     3.0
</pre><h3>biom.table.Table.align_to_dataframe</h3> <dl> 
<dt><b>Table.align_to_dataframe(metadata, axis='sample')</b></dt> 
<dd>Aligns dataframe against biom table, only keeping common ids.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>metadata</b> (pd.DataFrame)</dt> 
<dd>The metadata, either respect to the sample metadata or observation metadata.</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>The axis on which to operate.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A filtered biom table.</dd> 
<dt><b>pd.DataFrame</b></dt> 
<dd>A filtered metadata table.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; import pandas as pd
&gt;&gt;&gt; table = Table(np.array([[0, 0, 1, 1],
...                         [2, 2, 4, 4],
...                         [5, 5, 3, 3],
...                         [0, 0, 0, 1]]),
...               ['o1', 'o2', 'o3', 'o4'],
...               ['s1', 's2', 's3', 's4'])
&gt;&gt;&gt; metadata = pd.DataFrame([['a', 'control'],
...                          ['c', 'diseased'],
...                          ['b', 'control']],
...                         index=['s1', 's3', 's2'],
...                         columns=['Barcode', 'Treatment'])
&gt;&gt;&gt; res_table, res_metadata = table.align_to_dataframe(metadata)
&gt;&gt;&gt; print(res_table)
# Constructed from biom file
#OTU ID s1      s2      s3
o1      0.0     0.0     1.0
o2      2.0     2.0     4.0
o3      5.0     5.0     3.0
&gt;&gt;&gt; print(res_metadata)
   Barcode Treatment
s1       a   control
s2       b   control
s3       c  diseased
</pre><h3>biom.table.Table.align_tree</h3> <dl> 
<dt><b>Table.align_tree(tree, axis='observation')</b></dt> 
<dd>Aligns biom table against tree, only keeping common ids.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>tree</b> (skbio.TreeNode)</dt> 
<dd>The tree object, either respect to the sample metadata or observation metadata.</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>The axis on which to operate.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A filtered biom table.</dd> 
<dt><b>skbio.TreeNode</b></dt> 
<dd>A filtered skbio TreeNode object.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from skbio import TreeNode
&gt;&gt;&gt; table = Table(np.array([[0, 0, 1, 1],
...                         [2, 2, 4, 4],
...                         [5, 5, 3, 3],
...                         [0, 0, 0, 1]]),
...               ['o1', 'o2', 'o3', 'o4'],
...               ['s1', 's2', 's3', 's4'])
&gt;&gt;&gt; tree = TreeNode.read([u&quot;((o1,o2)f,o3)r;&quot;])
&gt;&gt;&gt; res_table, res_tree = table.align_tree(tree)
&gt;&gt;&gt; print(res_table)
# Constructed from biom file
#OTU ID s1      s2      s3      s4
o1      0.0     0.0     1.0     1.0
o2      2.0     2.0     4.0     4.0
o3      5.0     5.0     3.0     3.0
&gt;&gt;&gt; print(res_tree.ascii_art())
                    /-o1
          /f-------|
-r-------|          \-o2
         |
          \-o3
</pre><h3>biom.table.Table.collapse</h3> <dl> 
<dt><b>Table.collapse(f, collapse_f=None, norm=True, min_group_size=1, include_collapsed_metadata=True, one_to_many=False, one_to_many_mode='add', one_to_many_md_key='Path', strict=False, axis='sample')</b></dt> 
<dd>Collapse partitions in a table by metadata or by IDs <p>Partition data by metadata or IDs and then collapse each partition into a single vector.</p> <p>If <i>include_collapsed_metadata</i> is <b>True</b>, the metadata for the collapsed partition will be a category named 'collapsed_ids', in which a list of the original ids that made up the partition is retained</p> <p>The remainder is only relevant to setting <i>one_to_many</i> to <b>True</b>.</p> <p>If <i>one_to_many</i> is <b>True</b>, allow vectors to collapse into multiple bins if the metadata describe a one-many relationship. Supplied functions must allow for iteration support over the metadata key and must return a tuple of (path, bin) as to describe both the path in the hierarchy represented and the specific bin being collapsed into. The uniqueness of the bin is _not_ based on the path but by the name of the bin.</p> <p>The metadata value for the corresponding collapsed column may include more (or less) information about the collapsed data. For example, if collapsing &quot;FOO&quot;, and there are vectors that span three associations A, B, and C, such that vector 1 spans A and B, vector 2 spans B and C and vector 3 spans A and C, the resulting table will contain three collapsed vectors:</p> </dd>
</dl> <ul> <li>A, containing original vectors 1 and 3</li> <li>B, containing original vectors 1 and 2</li> <li>C, containing original vectors 2 and 3</li>
</ul>
<p>If a vector maps to the same partition multiple times, it will be counted multiple times.</p>
<p>There are two supported modes for handling one-to-many relationships via <i>one_to_many_mode</i>: <b>add</b> and <i>divide</i>. <b>add</b> will add the vector counts to each partition that the vector maps to, which may increase the total number of counts in the output table. <b>divide</b> will divide a vectors's counts by the number of metadata that the vector has before adding the counts to each partition. This will not increase the total number of counts in the output table.</p>
<p>If <i>one_to_many_md_key</i> is specified, that becomes the metadata key that describes the collapsed path. If a value is not specified, then it defaults to 'Path'.</p>
<p>If <i>strict</i> is specified, then all metadata pathways operated on must be indexable by <i>metadata_f</i>.</p>
<p><i>one_to_many</i> and <i>norm</i> are not supported together.</p>
<p><i>one_to_many</i> and <i>collapse_f</i> are not supported together.</p>
<p><i>one_to_many</i> and <i>min_group_size</i> are not supported together.</p>
<p>A final note on space consumption. At present, the <i>one_to_many</i> functionality requires a temporary dense matrix representation.</p> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>f</b> (function)</dt> 
<dd>Function that is used to determine what partition a vector belongs to</dd> 
<dt><b>collapse_f</b> (function, optional)</dt> 
<dd>Function that collapses a partition in a one-to-one collapse. The expected function signature is:</dd>
</dl> <p>dense or sparse_vector &lt;- collapse_f(Table, axis)</p><p>Defaults to a pairwise add.</p>
<dl> 
<dt><b>norm</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>True</b>, normalize the resulting table</dd> 
<dt><b>min_group_size</b> (int, optional)</dt> 
<dd>Defaults to <b>1</b>. The minimum size of a partition when performing a one-to-one collapse</dd> 
<dt><b>include_collapsed_metadata</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>True</b>, retain the collapsed metadata keyed by the original IDs of the associated vectors</dd> 
<dt><b>one_to_many</b> (bool, optional)</dt> 
<dd>Defaults to <b>False</b>. Perform a one-to-many collapse</dd> 
<dt><b>one_to_many_mode</b> ({'add', 'divide'}, optional)</dt> 
<dd>The way to reduce two vectors in a one-to-many collapse</dd> 
<dt><b>one_to_many_md_key</b> (str, optional)</dt> 
<dd>Defaults to &quot;Path&quot;. If <i>include_collapsed_metadata</i> is <b>True</b>, store the original vector metadata under this key</dd> 
<dt><b>strict</b> (bool, optional)</dt> 
<dd>Defaults to <b>False</b>. Requires full pathway data within a one-to-many structure</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to collapse</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>The collapsed table</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a <b>Table</b></p>

<pre>&gt;&gt;&gt; dt_rich = Table(
...    np.array([[5, 6, 7], [8, 9, 10], [11, 12, 13]]),
...    ['1', '2', '3'], ['a', 'b', 'c'],
...    [{'taxonomy': ['k__a', 'p__b']},
...     {'taxonomy': ['k__a', 'p__c']},
...     {'taxonomy': ['k__a', 'p__c']}],
...    [{'barcode': 'aatt'},
...     {'barcode': 'ttgg'},
...     {'barcode': 'aatt'}])
&gt;&gt;&gt; print(dt_rich)
# Constructed from biom file
#OTU ID a   b   c
1   5.0 6.0 7.0
2   8.0 9.0 10.0
3   11.0    12.0    13.0
</pre>
<p>Create Function to determine what partition a vector belongs to</p>

<pre>&gt;&gt;&gt; bin_f = lambda id_, x: x['taxonomy'][1]
&gt;&gt;&gt; obs_phy = dt_rich.collapse(
...    bin_f, norm=False, min_group_size=1,
...    axis='observation').sort(axis='observation')
&gt;&gt;&gt; print(obs_phy)
# Constructed from biom file
#OTU ID a   b   c
p__b    5.0 6.0 7.0
p__c    19.0    21.0    23.0
</pre><h3>biom.table.Table.concat</h3> <dl> 
<dt><b>Table.concat(others, axis='sample')</b></dt> 
<dd>Concatenate tables if axis is disjoint</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>others</b> (iterable of biom.Table, or a single biom.Table instance)</dt> 
<dd>Tables to concatenate</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to concatenate on. i.e., if axis is 'sample', then tables will be joined such that the set of sample IDs in the resulting table will be the union of sample IDs across all tables in others.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>DisjointIDError</b></dt> 
<dd>If IDs over the axis are not disjoint.</dd>
</dl>
<p>Notes</p>
<p>The type of the table is inherited from self.</p>
<p>Examples</p>
<p>Concatenate three tables in which the sample IDs are disjoint. Note the observation IDs in this example are not disjoint (although they can be):</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; a = Table(np.array([[0, 1, 2], [3, 4, 5]]), ['O1', 'O2'],
...                     ['S1', 'S2', 'S3'],
...                     [{'taxonomy': 'foo'}, {'taxonomy': 'bar'}])
&gt;&gt;&gt; b = Table(np.array([[6, 7, 8], [9, 10, 11]]), ['O3', 'O4'],
...                     ['S4', 'S5', 'S6'],
...                     [{'taxonomy': 'baz'}, {'taxonomy': 'foobar'}])
&gt;&gt;&gt; c = Table(np.array([[12, 13, 14], [15, 16, 17]]), ['O1', 'O5'],
...                     ['S7', 'S8', 'S9'],
...                     [{'taxonomy': 'foo'}, {'taxonomy': 'biz'}])
&gt;&gt;&gt; d = a.concat([b, c])
&gt;&gt;&gt; print(d)
# Constructed from biom file
#OTU ID S1      S2      S3      S4      S5      S6      S7      S8      S9
O1      0.0     1.0     2.0     0.0     0.0     0.0     12.0    13.0    14.0
O2      3.0     4.0     5.0     0.0     0.0     0.0     0.0     0.0     0.0
O3      0.0     0.0     0.0     6.0     7.0     8.0     0.0     0.0     0.0
O4      0.0     0.0     0.0     9.0     10.0    11.0    0.0     0.0     0.0
O5      0.0     0.0     0.0     0.0     0.0     0.0     15.0    16.0    17.0
</pre><h3>biom.table.Table.copy</h3> <dl> 
<dt><b>Table.copy()</b></dt> 
<dd>Returns a copy of the table</dd>
</dl><h3>biom.table.Table.data</h3> <dl> 
<dt><b>Table.data(id, axis='sample', dense=True)</b></dt> 
<dd>Returns data associated with an <i>id</i></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>id</b> (str)</dt> 
<dd>ID of the sample or observation whose data will be returned.</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>Axis to search for <i>id</i>.</dd> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>If <b>True</b>, return data as dense</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>np.ndarray or scipy.sparse.spmatrix</b></dt> 
<dd>np.ndarray if <b>dense</b>, otherwise scipy.sparse.spmatrix</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p><b>See also:</b></p> <dl> 
<dt><b><b>Table.get_value_by_ids</b></b></dt> 

</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; example_table.data('S1', axis='sample')
array([ 0.,  3.])
</pre><h3>biom.table.Table.del_metadata</h3> <dl> 
<dt><b>Table.del_metadata(keys=None, axis='whole')</b></dt> 
<dd>Remove metadata from an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>keys</b> (list of str, optional)</dt> 
<dd>The keys to remove from metadata. If None, all keys from the axis are removed.</dd> 
<dt><b>axis</b> ({'sample', 'observation', 'whole'}, optional)</dt> 
<dd>The axis to operate on. If 'whole', the operation is applied to both the sample and observation axes.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If the requested axis does not exist.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; tab = Table(np.array([[1, 2], [3, 4]]),
...             ['O1', 'O2'],
...             ['S1', 'S2'],
...             sample_metadata=[{'barcode': 'ATGC', 'env': 'A'},
...                              {'barcode': 'GGTT', 'env': 'B'}])
&gt;&gt;&gt; tab.del_metadata(keys=['env'])
&gt;&gt;&gt; for id, md in zip(tab.ids(), tab.metadata()):
...     print(id, list(md.items()))
S1 [('barcode', 'ATGC')]
S2 [('barcode', 'GGTT')]
</pre><h3>biom.table.Table.delimited_self</h3> <dl> 
<dt><b>Table.delimited_self(delim='\t', header_key=None, header_value=None, metadata_formatter=&lt;class 'str'&gt;, observation_column_name='#OTU ID', direct_io=None)</b></dt> 
<dd>Return self as a string in a delimited form <p>Default str output for the Table is just row/col ids and table data without any metadata</p> <p>Including observation metadata in output: If <b>header_key</b> is not <b>None</b>, the observation metadata with that name will be included in the delimited output. If <b>header_value</b> is also not <b>None</b>, the observation metadata will use the provided <b>header_value</b> as the observation metadata name (i.e., the column header) in the delimited output.</p> <p><b>metadata_formatter</b>: a function which takes a metadata entry and returns a formatted version that should be written to file</p> <p><b>observation_column_name</b>: the name of the first column in the output table, corresponding to the observation IDs. For example, the default will look something like:</p> </dd>
</dl> <p>#OTU ID Sample1 Sample2 OTU1 10 2 OTU2 4 8</p><h3>biom.table.Table.descriptive_equality</h3> <dl> 
<dt><b>Table.descriptive_equality(other)</b></dt> 
<dd>For use in testing, describe how the tables are not equal</dd>
</dl><h3>biom.table.Table.exists</h3> <dl> 
<dt><b>Table.exists(id, axis='sample')</b></dt> 
<dd>Returns whether id exists in axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>id: str</b></dt> 
<dd>id to check if exists</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to check</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>bool</b></dt> 
<dd><b>True</b> if <i>id</i> exists, <b>False</b> otherwise</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Check whether sample ID is in the table:</p>

<pre>&gt;&gt;&gt; table.exists('S1')
True
&gt;&gt;&gt; table.exists('S4')
False
</pre>
<p>Check whether an observation ID is in the table:</p>

<pre>&gt;&gt;&gt; table.exists('O1', 'observation')
True
&gt;&gt;&gt; table.exists('O3', 'observation')
False
</pre><h3>biom.table.Table.filter</h3> <dl> 
<dt><b>Table.filter(ids_to_keep, axis='sample', invert=False, inplace=True)</b></dt> 
<dd>Filter a table based on a function or iterable.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>ids_to_keep</b> (iterable, or function(values, id, metadata) -&gt; bool)</dt> 
<dd>If a function, it will be called with the values of the sample/observation, its id (a string) and the dictionary of metadata of each sample/observation, and must return a boolean. If it's an iterable, it must be a list of ids to keep.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>It controls whether to filter samples or observations and defaults to &quot;sample&quot;.</dd> 
<dt><b>invert</b> (bool, optional)</dt> 
<dd>Defaults to <b>False</b>. If set to <b>True</b>, discard samples or observations where <i>ids_to_keep</i> returns True</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. Whether to return a new table or modify itself.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>Returns itself if <i>inplace</i>, else returns a new filtered table.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table, with observation metadata and sample metadata:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'full_genome_available': True},
...                {'full_genome_available': False}],
...               [{'sample_type': 'a'}, {'sample_type': 'a'},
...                {'sample_type': 'b'}])
</pre>
<p>Define a function to keep only samples with sample_type == 'a'. This will drop sample S3, which has sample_type 'b':</p>

<pre>&gt;&gt;&gt; filter_fn = lambda val, id_, md: md['sample_type'] == 'a'
</pre>
<p>Get a filtered version of the table, leaving the original table untouched:</p>

<pre>&gt;&gt;&gt; new_table = table.filter(filter_fn, inplace=False)
&gt;&gt;&gt; print(table.ids())
['S1' 'S2' 'S3']
&gt;&gt;&gt; print(new_table.ids())
['S1' 'S2']
</pre>
<p>Using the same filtering function, discard all samples with sample_type 'a'. This will keep only sample S3, which has sample_type 'b':</p>

<pre>&gt;&gt;&gt; new_table = table.filter(filter_fn, inplace=False, invert=True)
&gt;&gt;&gt; print(table.ids())
['S1' 'S2' 'S3']
&gt;&gt;&gt; print(new_table.ids())
['S3']
</pre>
<p>Filter the table in-place using the same function (drop all samples where sample_type is not 'a'):</p>

<pre>&gt;&gt;&gt; table.filter(filter_fn)
2 x 2 &lt;class 'biom.table.Table'&gt; with 2 nonzero entries (50% dense)
&gt;&gt;&gt; print(table.ids())
['S1' 'S2']
</pre>
<p>Filter out all observations in the table that do not have full_genome_available == True. This will filter out observation O2:</p>

<pre>&gt;&gt;&gt; filter_fn = lambda val, id_, md: md['full_genome_available']
&gt;&gt;&gt; table.filter(filter_fn, axis='observation')
1 x 2 &lt;class 'biom.table.Table'&gt; with 0 nonzero entries (0% dense)
&gt;&gt;&gt; print(table.ids(axis='observation'))
['O1']
</pre><h3>biom.table.Table.from_adjacency</h3> <dl> 
<dt><b>static Table.from_adjacency(lines)</b></dt> 
<dd>Parse an adjacency format into BIOM</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>lines</b> (list, str, or file-like object)</dt> 
<dd>The tab delimited data to parse</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A BIOM <b>Table</b> object</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>ValueError</b></dt> 
<dd>If the input is not an iterable or file-like object.</dd> 
<dt><b>ValueError</b></dt> 
<dd>If the data is incorrectly formatted.</dd>
</dl>
<p>Notes</p>
<p>The input is expected to be of the form: observation, sample, value. A header is not required, but if present, it must be of the form:</p>
<p>#OTU ID&lt;tab&gt;SampleID&lt;tab&gt;value</p>
<p>Examples</p>
<p>Parse tab separated adjacency data into a table:</p>

<pre>&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; from io import StringIO
&gt;&gt;&gt; data = 'a\tb\t1\na\tc\t2\nd\tc\t3'
&gt;&gt;&gt; data_fh = StringIO(data)
&gt;&gt;&gt; test_table = Table.from_adjacency(data_fh)
</pre><h3>biom.table.Table.from_hdf5</h3> <dl> 
<dt><b>classmethod Table.from_hdf5(h5grp, ids=None, axis='sample', parse_fs=None, subset_with_metadata=True)</b></dt> 
<dd>Parse an HDF5 formatted BIOM table <p>If ids is provided, only the samples/observations listed in ids (depending on the value of axis) will be loaded</p> <p>The expected structure of this group is below. A few basic definitions, N is the number of observations and M is the number of samples. Data are stored in both compressed sparse row (for observation oriented operations) and compressed sparse column (for sample oriented operations).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>h5grp</b> (a h5py <b>Group</b> or an open h5py <b>File</b>)</dt> 
<dd>The object to load from</dd> 
<dt><b>ids</b> (iterable)</dt> 
<dd>The sample/observation ids of the samples/observations that we need to retrieve from the hdf5 biom table</dd> 
<dt><b>axis</b> ('sample', 'observation', optional)</dt> 
<dd>The axis to subset on</dd> 
<dt><b>parse_fs</b> (dict, optional)</dt> 
<dd>Specify custom parsing functions for metadata fields. This dict is expected to be {'metadata_field': function}, where the function signature is (object) corresponding to a single row in the associated metadata dataset. The return from this function an object as well, and is the parsed representation of the metadata.</dd> 
<dt><b>subset_with_metadata</b> (bool, optional)</dt> 
<dd>When subsetting (i.e., <i>ids</i> is <i>not None</i>), whether to also parse the metadata. By default, the metadata are also subset. The reason for exposing this functionality is that, for large tables, there exists a very large overhead for this metadata manipulation.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A BIOM <b>Table</b> object</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>ValueError</b></dt> 
<dd>If <i>ids</i> are not a subset of the samples or observations ids present in the hdf5 biom table If h5grp is not a HDF5 file or group</dd>
</dl>
<p><b>See also:</b></p> <dl> 
<dt><b><b>Table.to_hdf5</b></b></dt> 

</dl>
<p>Notes</p>
<p>The expected HDF5 group structure is below. An example of an HDF5 file in DDL can be found here [1].</p> <ul> <li>./id : str, an arbitrary ID # noqa</li> <li>./type : str, the table type (e.g, OTU table) # noqa</li> <li>./format-url : str, a URL that describes the format # noqa</li> <li>./format-version : two element tuple of int32, major and minor # noqa</li> <li>./generated-by : str, what generated this file # noqa</li> <li>./creation-date : str, ISO format # noqa</li> <li>./shape : two element tuple of int32, N by M # noqa</li> <li>./nnz : int32 or int64, number of non zero elems # noqa</li> <li>./observation : Group # noqa</li> <li>./observation/ids : (N,) dataset of str or vlen str # noqa</li> <li>./observation/matrix : Group # noqa</li> <li>./observation/matrix/data : (nnz,) dataset of float64 # noqa</li> <li>./observation/matrix/indices : (nnz,) dataset of int32 # noqa</li> <li>./observation/matrix/indptr : (M+1,) dataset of int32 # noqa</li> <li>./observation/metadata : Group # noqa</li> <li>[./observation/metadata/foo] : Optional, (N,) dataset of any valid HDF5 type in index order with IDs. # noqa</li> <li>./observation/group-metadata : Group # noqa</li> <li>[./observation/group-metadata/foo] : Optional, (?,) dataset of group metadata that relates IDs # noqa</li> <li>[./observation/group-metadata/foo.attrs['data_type']] : attribute of the foo dataset that describes contained type (e.g., newick) # noqa</li> <li>./sample : Group # noqa</li> <li>./sample/ids : (M,) dataset of str or vlen str # noqa</li> <li>./sample/matrix : Group # noqa</li> <li>./sample/matrix/data : (nnz,) dataset of float64 # noqa</li> <li>./sample/matrix/indices : (nnz,) dataset of int32 # noqa</li> <li>./sample/matrix/indptr : (N+1,) dataset of int32 # noqa</li> <li>./sample/metadata : Group # noqa</li> <li>[./sample/metadata/foo] : Optional, (M,) dataset of any valid HDF5 type in index order with IDs. # noqa</li> <li>./sample/group-metadata : Group # noqa</li> <li>[./sample/group-metadata/foo] : Optional, (?,) dataset of group metadata that relates IDs # noqa</li> <li>[./sample/group-metadata/foo.attrs['data_type']] : attribute of the foo dataset that describes contained type (e.g., newick) # noqa</li>
</ul>
<p>The '?' character on the dataset size means that it can be of arbitrary length.</p>
<p>The expected structure for each of the metadata datasets is a list of atomic type objects (int, float, str, ...), where the index order of the list corresponds to the index order of the relevant axis IDs. Special metadata fields have been defined, and they are stored in a specific way. Currently, the available special metadata fields are:</p> <ul> <li>taxonomy: (N, ?) dataset of str or vlen str</li> <li>KEGG_Pathways: (N, ?) dataset of str or vlen str</li> <li>collapsed_ids: (N, ?) dataset of str or vlen str</li>
</ul>
<p>References</p>
<dl> 
<dt>[1]</dt> 
<dd>&lt;http://biom-format.org/documentation/format_versions/biom-2.1.html&gt; <p>Examples</p>  <pre>&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; from biom.util import biom_open
&gt;&gt;&gt; with biom_open('rich_sparse_otu_table_hdf5.biom') as f
&gt;&gt;&gt;     t = Table.from_hdf5(f)
    </pre> <p>Parse a hdf5 biom table subsetting observations &gt;&gt;&gt; from biom.util import biom_open # doctest: +SKIP &gt;&gt;&gt; from biom.parse import parse_biom_table &gt;&gt;&gt; with biom_open('rich_sparse_otu_table_hdf5.biom') as f # doctest: +SKIP &gt;&gt;&gt; t = Table.from_hdf5(f, ids=[&quot;GG_OTU_1&quot;], ... axis='observation') # doctest: +SKIP</p> </dd>
</dl><h3>biom.table.Table.from_json</h3> <dl> 
<dt><b>classmethod Table.from_json(json_table, data_pump=None, input_is_dense=False)</b></dt> 
<dd>Parse a biom otu table type</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>json_table</b> (dict)</dt> 
<dd>A JSON object or dict that represents the BIOM table</dd> 
<dt><b>data_pump</b> (tuple or None)</dt> 
<dd>A secondary source of data</dd> 
<dt><b>input_is_dense</b> (bool)</dt> 
<dd>If <i>True</i>, the data contained will be interpretted as dense</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 

</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; json_obj = {&quot;id&quot;: &quot;None&quot;,
...             &quot;format&quot;: &quot;Biological Observation Matrix 1.0.0&quot;,
...             &quot;format_url&quot;: &quot;http://biom-format.org&quot;,
...             &quot;generated_by&quot;: &quot;foo&quot;,
...             &quot;type&quot;: &quot;OTU table&quot;,
...             &quot;date&quot;: &quot;2014-06-03T14:24:40.884420&quot;,
...             &quot;matrix_element_type&quot;: &quot;float&quot;,
...             &quot;shape&quot;: [5, 6],
...             &quot;data&quot;: [[0,2,1.0],
...                      [1,0,5.0],
...                      [1,1,1.0],
...                      [1,3,2.0],
...                      [1,4,3.0],
...                      [1,5,1.0],
...                      [2,2,1.0],
...                      [2,3,4.0],
...                      [2,5,2.0],
...                      [3,0,2.0],
...                      [3,1,1.0],
...                      [3,2,1.0],
...                      [3,5,1.0],
...                      [4,1,1.0],
...                      [4,2,1.0]],
...             &quot;rows&quot;: [{&quot;id&quot;: &quot;GG_OTU_1&quot;, &quot;metadata&quot;: None},
...                      {&quot;id&quot;: &quot;GG_OTU_2&quot;, &quot;metadata&quot;: None},
...                      {&quot;id&quot;: &quot;GG_OTU_3&quot;, &quot;metadata&quot;: None},
...                      {&quot;id&quot;: &quot;GG_OTU_4&quot;, &quot;metadata&quot;: None},
...                      {&quot;id&quot;: &quot;GG_OTU_5&quot;, &quot;metadata&quot;: None}],
...             &quot;columns&quot;: [{&quot;id&quot;: &quot;Sample1&quot;, &quot;metadata&quot;: None},
...                         {&quot;id&quot;: &quot;Sample2&quot;, &quot;metadata&quot;: None},
...                         {&quot;id&quot;: &quot;Sample3&quot;, &quot;metadata&quot;: None},
...                         {&quot;id&quot;: &quot;Sample4&quot;, &quot;metadata&quot;: None},
...                         {&quot;id&quot;: &quot;Sample5&quot;, &quot;metadata&quot;: None},
...                         {&quot;id&quot;: &quot;Sample6&quot;, &quot;metadata&quot;: None}]
...             }
&gt;&gt;&gt; t = Table.from_json(json_obj)
</pre><h3>biom.table.Table.from_tsv</h3> <dl> 
<dt><b>static Table.from_tsv(lines, obs_mapping, sample_mapping, process_func, **kwargs)</b></dt> 
<dd>Parse a tab separated (observation x sample) formatted BIOM table</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>lines</b> (list, or file-like object)</dt> 
<dd>The tab delimited data to parse</dd> 
<dt><b>obs_mapping</b> (dict or None)</dt> 
<dd>The corresponding observation metadata</dd> 
<dt><b>sample_mapping</b> (dict or None)</dt> 
<dd>The corresponding sample metadata</dd> 
<dt><b>process_func</b> (function)</dt> 
<dd>A function to transform the observation metadata</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A BIOM <b>Table</b> object</dd>
</dl>
<p>Examples</p>
<p>Parse tab separated data into a table:</p>

<pre>&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; from io import StringIO
&gt;&gt;&gt; tsv = 'a\tb\tc\n1\t2\t3\n4\t5\t6'
&gt;&gt;&gt; tsv_fh = StringIO(tsv)
&gt;&gt;&gt; func = lambda x : x
&gt;&gt;&gt; test_table = Table.from_tsv(tsv_fh, None, None, func)
</pre><h3>biom.table.Table.get_table_density</h3> <dl> 
<dt><b>Table.get_table_density()</b></dt> 
<dd>Returns the fraction of nonzero elements in the table.</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>float</b></dt> 
<dd>The fraction of nonzero elements in the table</dd>
</dl>
<h3>biom.table.Table.get_value_by_ids</h3> <dl> 
<dt><b>Table.get_value_by_ids(obs_id, samp_id)</b></dt> 
<dd>Return value in the matrix corresponding to <b>(obs_id, samp_id)</b></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>obs_id</b> (str)</dt> 
<dd>The ID of the observation</dd> 
<dt><b>samp_id</b> (str)</dt> 
<dd>The ID of the sample</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>float</b></dt> 
<dd>The data value corresponding to the specified matrix position</dd>
</dl>
<p><b>See also:</b></p> <dl> 
<dt><b><b>Table.data</b></b></dt> 

</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'Z3'])
</pre>
<p>Retrieve the number of counts for observation <i>O1</i> in sample <i>Z3</i>.</p>

<pre>&gt;&gt;&gt; print(table.get_value_by_ids('O2', 'Z3'))
42.0
</pre><h3>biom.table.Table.group_metadata</h3> <dl> 
<dt><b>Table.group_metadata(axis='sample')</b></dt> 
<dd>Return the group metadata of the given axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>Axis to search for the group metadata. Defaults to 'sample'</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>dict</b></dt> 
<dd>The corresponding group metadata for the given axis</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table, with group observation metadata and no group sample metadata:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; group_observation_md = {'tree': ('newick', '(O1:0.3,O2:0.4);')}
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               observation_group_metadata=group_observation_md)
</pre>
<p>Get the observation group metadata:</p>

<pre>&gt;&gt;&gt; table.group_metadata(axis='observation')
{'tree': ('newick', '(O1:0.3,O2:0.4);')}
</pre>
<p>Get the sample group metadata:</p>
<p>&gt;&gt; table.group_metadata() None</p><h3>biom.table.Table.head</h3> <dl> 
<dt><b>Table.head(n=5, m=5)</b></dt> 
<dd>Get the first n rows and m columns from self</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>n</b> (int, optional)</dt> 
<dd>The number of rows (observations) to get. This number must be greater than 0. If not specified, 5 rows will be retrieved.</dd> 
<dt><b>m</b> (int, optional)</dt> 
<dd>The number of columns (samples) to get. This number must be greater than 0. If not specified, 5 columns will be retrieved.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>The subset table.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>IndexError</b></dt> 
<dd>If <i>n</i> or <i>m</i> are &lt;= 0.</dd>
</dl>
<p>Notes</p>
<p>Like <i>head</i> for Linux like systems, requesting more rows (or columns) than exists will silently work.</p>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; data = np.arange(100).reshape(5, 20)
&gt;&gt;&gt; obs_ids = ['O%d' % i for i in range(1, 6)]
&gt;&gt;&gt; samp_ids = ['S%d' % i for i in range(1, 21)]
&gt;&gt;&gt; table = Table(data, obs_ids, samp_ids)
&gt;&gt;&gt; print(table.head())
# Constructed from biom file
#OTU ID S1  S2  S3  S4  S5
O1  0.0 1.0 2.0 3.0 4.0
O2  20.0 21.0 22.0 23.0 24.0
O3  40.0 41.0 42.0 43.0 44.0
O4  60.0 61.0 62.0 63.0 64.0
O5  80.0 81.0 82.0 83.0 84.0
</pre><h3>biom.table.Table.ids</h3> <dl> 
<dt><b>Table.ids(axis='sample')</b></dt> 
<dd>Return the ids along the given axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>Axis to return ids from. Defaults to 'sample'</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>1-D numpy array</b></dt> 
<dd>The ids along the given axis</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Get the ids along the observation axis:</p>

<pre>&gt;&gt;&gt; print(table.ids(axis='observation'))
['O1' 'O2']
</pre>
<p>Get the ids along the sample axis:</p>

<pre>&gt;&gt;&gt; print(table.ids())
['S1' 'S2' 'S3']
</pre><h3>biom.table.Table.index</h3> <dl> 
<dt><b>Table.index(id, axis)</b></dt> 
<dd>Return the index of the identified sample/observation.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>id</b> (str)</dt> 
<dd>ID of the sample or observation whose index will be returned.</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>Axis to search for <i>id</i>.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>int</b></dt> 
<dd>Index of the sample/observation identified by <i>id</i>.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd> 
<dt><b>UnknownIDError</b></dt> 
<dd>If provided an unrecognized sample/observation ID.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Get the index of the observation with ID &quot;O2&quot;:</p>

<pre>&gt;&gt;&gt; table.index('O2', 'observation')
1
</pre>
<p>Get the index of the sample with ID &quot;S1&quot;:</p>

<pre>&gt;&gt;&gt; table.index('S1', 'sample')
0
</pre><h3>biom.table.Table.is_empty</h3> <dl> 
<dt><b>Table.is_empty()</b></dt> 
<dd>Check whether the table is empty</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>bool</b></dt> 
<dd><b>True</b> if the table is empty, <b>False</b> otherwise</dd>
</dl>
<h3>biom.table.Table.iter</h3> <dl> 
<dt><b>Table.iter(dense=True, axis='sample')</b></dt> 
<dd>Yields <b>(value, id, metadata)</b></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>False</b>, yield compressed sparse row or compressed sparse columns if <i>axis</i> is 'observation' or 'sample', respectively.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to iterate over.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>GeneratorType</b></dt> 
<dd>A generator that yields (values, id, metadata)</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'Z3'])
</pre>
<p>Iter over samples and keep those that start with an Z:</p>

<pre>&gt;&gt;&gt; [(values, id, metadata)
...     for values, id, metadata in table.iter() if id[0]=='Z']
[(array([  1.,  42.]), 'Z3', None)]
</pre>
<p>Iter over observations and add the 2nd column of the values</p>

<pre>&gt;&gt;&gt; col = [values[1] for values, id, metadata in table.iter()]
&gt;&gt;&gt; sum(col)
46.0
</pre><h3>biom.table.Table.iter_data</h3> <dl> 
<dt><b>Table.iter_data(dense=True, axis='sample')</b></dt> 
<dd>Yields axis values</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>False</b>, yield compressed sparse row or compressed sparse columns if <i>axis</i> is 'observation' or 'sample', respectively.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>Axis to iterate over.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>generator</b></dt> 
<dd>Yields list of values for each value in <i>axis</i></dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If axis other than 'sample' or 'observation' passed</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; data = np.arange(30).reshape(3,10) # 3 X 10 OTU X Sample table
&gt;&gt;&gt; obs_ids = ['o1', 'o2', 'o3']
&gt;&gt;&gt; sam_ids = ['s%i' %i for i in range(1,11)]
&gt;&gt;&gt; bt = Table(data, observation_ids=obs_ids, sample_ids=sam_ids)
</pre>
<p>Lets find the sample with the largest sum</p>

<pre>&gt;&gt;&gt; sample_gen = bt.iter_data(axis='sample')
&gt;&gt;&gt; max_sample_count = max([sample.sum() for sample in sample_gen])
&gt;&gt;&gt; print(max_sample_count)
57.0
</pre><h3>biom.table.Table.iter_pairwise</h3> <dl> 
<dt><b>Table.iter_pairwise(dense=True, axis='sample', tri=True, diag=False)</b></dt> 
<dd>Pairwise iteration over self</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>False</b>, yield compressed sparse row or compressed sparse columns if <i>axis</i> is 'observation' or 'sample', respectively.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to iterate over.</dd> 
<dt><b>tri</b> (bool, optional)</dt> 
<dd>If <b>True</b>, just yield [i, j] and not [j, i]</dd> 
<dt><b>diag</b> (bool, optional)</dt> 
<dd>If <b>True</b>, yield [i, i]</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>GeneratorType</b></dt> 
<dd>Yields [(val_i, id_i, metadata_i), (val_j, id_j, metadata_j)]</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 

</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
</pre>
<p>By default, only the upper triangle without the diagonal of the resulting pairwise combinations is yielded.</p>

<pre>&gt;&gt;&gt; iter_ = example_table.iter_pairwise()
&gt;&gt;&gt; for (val_i, id_i, md_i), (val_j, id_j, md_j) in iter_:
...     print(id_i, id_j)
S1 S2
S1 S3
S2 S3
</pre>
<p>The full pairwise combinations can also be yielded though.</p>

<pre>&gt;&gt;&gt; iter_ = example_table.iter_pairwise(tri=False, diag=True)
&gt;&gt;&gt; for (val_i, id_i, md_i), (val_j, id_j, md_j) in iter_:
...     print(id_i, id_j)
S1 S1
S1 S2
S1 S3
S2 S1
S2 S2
S2 S3
S3 S1
S3 S2
S3 S3
</pre><h3>biom.table.Table.length</h3> <dl> 
<dt><b>Table.length(axis='sample')</b></dt> 
<dd>Return the length of an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; print(example_table.length(axis='sample'))
3
&gt;&gt;&gt; print(example_table.length(axis='observation'))
2
</pre><h3>biom.table.Table.max</h3> <dl> 
<dt><b>Table.max(axis='sample')</b></dt> 
<dd>Get the maximum nonzero value over an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation', 'whole'}, optional)</dt> 
<dd>Defaults to &quot;sample&quot;. The axis over which to calculate maxima.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>scalar of self.dtype or np.array of self.dtype</b></dt> 

</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; print(example_table.max(axis='observation'))
[ 2.  5.]
</pre><h3>biom.table.Table.merge</h3> <dl> 
<dt><b>Table.merge(other, sample='union', observation='union', sample_metadata_f=&lt;function prefer_self&gt;, observation_metadata_f=&lt;function prefer_self&gt;)</b></dt> 
<dd>Merge two tables together <p>The axes, samples and observations, can be controlled independently. Both can work on either &quot;union&quot; or &quot;intersection&quot;.</p> <p><i>sample_metadata_f</i> and <i>observation_metadata_f</i> define how to merge metadata between tables. The default is to just keep the metadata associated to self if self has metadata otherwise take metadata from other. These functions are given both metadata dicts and must return a single metadata dict</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>other</b> (biom.Table or Iterable of Table)</dt> 
<dd>The other table to merge with this one. If an iterable, the tables are expected to not have metadata.</dd> 
<dt><b>sample</b> ('union', 'intersection', optional)</dt> 
<dd>How the sample axis is handled</dd> 
<dt><b>observation</b> ('union', 'intersection', optional)</dt> 
<dd>How the observation axis is handled</dd> 
<dt><b>sample_metadata_f</b> (function, optional)</dt> 
<dd>Defaults to <b>biom.util.prefer_self</b>. Defines how to handle sample metadata during merge.</dd> 
<dt><b>obesrvation_metadata_f</b> (function, optional)</dt> 
<dd>Defaults to <b>biom.util.prefer_self</b>. Defines how to handle observation metdata during merge.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>The merged table</dd>
</dl>
<p>Notes</p> <dl> 
<dt>•</dt> 

</dl> <dl> 
<dt><b>If <b>sample_metadata_f</b> and <b>observation_metadata_f</b> are None,</b></dt> 
<dd>then a fast merge is applied.</dd>
</dl>
<ul> <li>There is an implicit type conversion to <b>float</b>.</li> <li>The return type is always that of <b>self</b></li>
</ul>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x2 table and a 3x2 table:</p>

<pre>&gt;&gt;&gt; d_a = np.asarray([[2, 0], [6, 1]])
&gt;&gt;&gt; t_a = Table(d_a, ['O1', 'O2'], ['S1', 'S2'])
&gt;&gt;&gt; d_b = np.asarray([[4, 5], [0, 3], [10, 10]])
&gt;&gt;&gt; t_b = Table(d_b, ['O1', 'O2', 'O3'], ['S1', 'S2'])
</pre>
<p>Merging the table results in the overlapping samples/observations (see <i>O1</i> and <i>S2</i>) to be summed and the non-overlapping ones to be added to the resulting table (see <i>S3</i>).</p>

<pre>&gt;&gt;&gt; merged_table = t_a.merge(t_b)
&gt;&gt;&gt; print(merged_table)
# Constructed from biom file
#OTU ID S1      S2
O1      6.0     5.0
O2      6.0     4.0
O3      10.0    10.0
</pre><h3>biom.table.Table.metadata</h3> <dl> 
<dt><b>Table.metadata(id=None, axis='sample')</b></dt> 
<dd>Return the metadata of the identified sample/observation.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>id</b> (str)</dt> 
<dd>ID of the sample or observation whose index will be returned.</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>Axis to search for <i>id</i>.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>defaultdict or None</b></dt> 
<dd>The corresponding metadata <b>defaultdict</b> or <b>None</b> of that axis does not have metadata.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd> 
<dt><b>UnknownIDError</b></dt> 
<dd>If provided an unrecognized sample/observation ID.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table, with observation metadata and no sample metadata:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'foo': 'bar'}, {'x': 'y'}], None)
</pre>
<p>Get the metadata of the observation with ID &quot;O2&quot;:</p>

<pre>&gt;&gt;&gt; # casting to `dict` as the return is `defaultdict`
&gt;&gt;&gt; dict(table.metadata('O2', 'observation'))
{'x': 'y'}
</pre>
<p>Get the metadata of the sample with ID &quot;S1&quot;:</p>

<pre>&gt;&gt;&gt; table.metadata('S1', 'sample') is None
True
</pre><h3>biom.table.Table.metadata_to_dataframe</h3> <dl> 
<dt><b>Table.metadata_to_dataframe(axis)</b></dt> 
<dd>Convert axis metadata to a Pandas DataFrame</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>The axis to operate on.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>pd.DataFrame</b></dt> 
<dd>A DataFrame indexed by the ids of the desired axis, columns by the metadata keys over that axis.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If the requested axis isn't recognized</dd> 
<dt><b>KeyError</b></dt> 
<dd>IF the requested axis does not have metadata</dd> 
<dt><b>TypeError</b></dt> 
<dd>If a metadata column is a list or tuple, but is jagged over the axis.</dd>
</dl>
<p>Notes</p>
<p>Nested metadata (e.g., KEGG_Pathways) is not supported.</p>
<p>Metadata which are lists or tuples (e.g., taxonomy) are expanded such that each index position is a unique column. For instance, the key taxonomy will become &quot;taxonomy_0&quot;, &quot;taxonomy_1&quot;, etc where &quot;taxonomy_0&quot; corresponds to the 0th index position of the taxonomy.</p>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; example_table.metadata_to_dataframe('observation')
   taxonomy_0     taxonomy_1
O1   Bacteria     Firmicutes
O2   Bacteria  Bacteroidetes
</pre><h3>biom.table.Table.min</h3> <dl> 
<dt><b>Table.min(axis='sample')</b></dt> 
<dd>Get the minimum nonzero value over an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation', 'whole'}, optional)</dt> 
<dd>Defaults to &quot;sample&quot;. The axis over which to calculate minima.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>scalar of self.dtype or np.array of self.dtype</b></dt> 

</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; print(example_table.min(axis='sample'))
[ 3.  1.  2.]
</pre><h3>biom.table.Table.nonzero</h3> <dl> 
<dt><b>Table.nonzero()</b></dt> 
<dd>Yields locations of nonzero elements within the data matrix</dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>generator</b></dt> 
<dd>Yields <b>(observation_id, sample_id)</b> for each nonzero element</dd>
</dl>
<h3>biom.table.Table.nonzero_counts</h3> <dl> 
<dt><b>Table.nonzero_counts(axis, binary=True)</b></dt> 
<dd>Get nonzero summaries about an axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation', 'whole'})</dt> 
<dd>The axis on which to count nonzero entries</dd> 
<dt><b>binary</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>True</b>, return number of nonzero entries. If <b>False</b>, sum the values of the entries.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>numpy.array</b></dt> 
<dd>Counts in index order to the axis</dd>
</dl>
<h3>biom.table.Table.norm</h3> <dl> 
<dt><b>Table.norm(axis='sample', inplace=True)</b></dt> 
<dd>Normalize in place sample values by an observation, or vice versa.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to use for normalization.</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>True</b>, performs the normalization in place. Otherwise, returns a new table with the normalization applied.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>The normalized table</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x2 table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[2, 0], [6, 1]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2'])
</pre>
<p>Get a version of the table normalized on the 'sample' axis, leaving the original table untouched:</p>

<pre>&gt;&gt;&gt; new_table = table.norm(inplace=False)
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2
O1  2.0 0.0
O2  6.0 1.0
&gt;&gt;&gt; print(new_table)
# Constructed from biom file
#OTU ID S1  S2
O1  0.25    0.0
O2  0.75    1.0
</pre>
<p>Get a version of the table normalized on the 'observation' axis, again leaving the original table untouched:</p>

<pre>&gt;&gt;&gt; new_table = table.norm(axis='observation', inplace=False)
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2
O1  2.0 0.0
O2  6.0 1.0
&gt;&gt;&gt; print(new_table)
# Constructed from biom file
#OTU ID S1  S2
O1  1.0 0.0
O2  0.857142857143  0.142857142857
</pre>
<p>Do the same normalization on 'observation', this time in-place:</p>

<pre>&gt;&gt;&gt; table.norm(axis='observation')
2 x 2 &lt;class 'biom.table.Table'&gt; with 3 nonzero entries (75% dense)
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2
O1  1.0 0.0
O2  0.857142857143  0.142857142857
</pre><h3>biom.table.Table.pa</h3> <dl> 
<dt><b>Table.pa(inplace=True)</b></dt> 
<dd>Convert the table to presence/absence data</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b></dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>Returns itself if <i>inplace</i>, else returns a new presence/absence table.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; import numpy as np
</pre>
<p>Create a 2x3 BIOM table</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Convert to presence/absence data</p>

<pre>&gt;&gt;&gt; _ = table.pa()
&gt;&gt;&gt; print(table.data('O1', 'observation'))
[ 0.  0.  1.]
&gt;&gt;&gt; print(table.data('O2', 'observation'))
[ 1.  1.  1.]
</pre><h3>biom.table.Table.partition</h3> <dl> 
<dt><b>Table.partition(f, axis='sample', remove_empty=False, ignore_none=False)</b></dt> 
<dd>Yields partitions</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>f</b> (function, dict)</dt> 
<dd><i>f</i> is given the ID and metadata of the vector and must return what partition the vector is part of. If <i>dict</i>, a mapping of either ID -&gt; group, or group -&gt; [list, of, ID] must be provided.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to iterate over</dd> 
<dt><b>remove_empty</b> (bool, optional)</dt> 
<dd>If <i>True</i>, remove empty vectors from a partition. Default is <i>False</i>.</dd> 
<dt><b>ignore_none</b> (bool, optional)</dt> 
<dd>If <i>True</i>, ignore partitions with the label <i>None</i>. Default is <i>False</i>.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>GeneratorType</b></dt> 
<dd>A generator that yields (partition, <i>Table</i>)</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; from biom.util import unzip
</pre>
<p>Create a 2x3 BIOM table, with observation metadata and sample metadata:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'full_genome_available': True},
...                {'full_genome_available': False}],
...               [{'sample_type': 'a'}, {'sample_type': 'a'},
...                {'sample_type': 'b'}])
</pre>
<p>Define a function to bin by sample_type</p>

<pre>&gt;&gt;&gt; f = lambda id_, md: md['sample_type']
</pre>
<p>Partition the table and view results</p>

<pre>&gt;&gt;&gt; bins, tables = table.partition(f)
&gt;&gt;&gt; print(bins[1])
# Constructed from biom file
#OTU ID S1  S2
O1  0.0 0.0
O2  1.0 3.0
&gt;&gt;&gt; print(tables[1])
# Constructed from biom file
#OTU ID S3
O1  1.0
O2  42.0
</pre><h3>biom.table.Table.rankdata</h3> <dl> 
<dt><b>Table.rankdata(axis='sample', inplace=True, method='average')</b></dt> 
<dd>Convert values to rank abundances from smallest to largest</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to use for ranking.</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. If <b>True</b>, performs the ranking in place. Otherwise, returns a new table with ranking applied.</dd> 
<dt><b>method</b> (str, optional)</dt> 
<dd>The method for handling ties in counts. This can be any valid string that can be passed to <i>scipy.stats.rankdata</i>.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>The rank-abundance-transformed table.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>ValueError</b></dt> 
<dd>If unknown <b>method</b> is provided.</dd>
</dl>
<p><b>See also:</b></p> <dl> 
<dt><b><b>scipy.stats.rankdata</b></b></dt> 

</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom import Table
&gt;&gt;&gt; data = np.array([[ 99,  12,   8], [  0,  42,   7],
...                  [112,  42,   6], [  5,  75,   5]])
&gt;&gt;&gt; t = Table(data, sample_ids=['s1', 's2', 's3'],
...           observation_ids=['o1', 'o2', 'o3', 'o4'])
</pre>
<p>Convert observation counts to their ranked abundance, from smallest to largest.</p>

<pre>&gt;&gt;&gt; print(t.rankdata())
# Constructed from biom file
#OTU ID s1      s2      s3
o1      2.0     1.0     4.0
o2      0.0     2.5     3.0
o3      3.0     2.5     2.0
o4      1.0     4.0     1.0
</pre><h3>biom.table.Table.reduce</h3> <dl> 
<dt><b>Table.reduce(f, axis)</b></dt> 
<dd>Reduce over axis using function <i>f</i></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>f</b> (function)</dt> 
<dd>The function to use for the reduce operation</dd> 
<dt><b>axis</b> ({'sample', 'observation'})</dt> 
<dd>The axis on which to operate</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>numpy.array</b></dt> 
<dd>A one-dimensional array representing the reduced rows (observations) or columns (samples) of the data matrix</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If <i>axis</i> is neither &quot;sample&quot; nor &quot;observation&quot;</dd> 
<dt><b>TableException</b></dt> 
<dd>If the table's data matrix is empty</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 table</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'foo': 'bar'}, {'x': 'y'}], None)
</pre>
<p>Create a reduce function</p>

<pre>&gt;&gt;&gt; func = lambda x, y: x + y
</pre>
<p>Reduce table on samples</p>

<pre>&gt;&gt;&gt; table.reduce(func, 'sample')
array([  1.,   3.,  43.])
</pre>
<p>Reduce table on observations</p>

<pre>&gt;&gt;&gt; table.reduce(func, 'observation')
array([  1.,  46.])
</pre><h3>biom.table.Table.remove_empty</h3> <dl> 
<dt><b>Table.remove_empty(axis='whole', inplace=True)</b></dt> 
<dd>Remove empty samples or observations from the table</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'whole', 'sample', 'observation'}, optional)</dt> 
<dd>The axis on which to operate.</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>If <b>True</b> vectors are removed in <b>self</b>; if <b>False</b> the vectors are removed in a new table is returned.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>A table object with the zero'd rows, or columns removed as specified by the <i>axis</i> parameter.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If the axis is not recognized.</dd>
</dl>
<h3>biom.table.Table.sort</h3> <dl> 
<dt><b>Table.sort(sort_f=&lt;function natsort&gt;, axis='sample')</b></dt> 
<dd>Return a table sorted along axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>sort_f</b> (function, optional)</dt> 
<dd>Defaults to <b>biom.util.natsort</b>. A function that takes a list of values and sorts it</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A table whose samples or observations are sorted according to the <i>sort_f</i> function</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[1, 0, 4], [1, 3, 0]])
&gt;&gt;&gt; table = Table(data, ['O2', 'O1'], ['S2', 'S1', 'S3'])
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S2  S1  S3
O2  1.0 0.0 4.0
O1  1.0 3.0 0.0
</pre>
<p>Sort the order of samples in the table using the default natural sorting:</p>

<pre>&gt;&gt;&gt; new_table = table.sort()
&gt;&gt;&gt; print(new_table)
# Constructed from biom file
#OTU ID S1  S2  S3
O2  0.0 1.0 4.0
O1  3.0 1.0 0.0
</pre>
<p>Sort the order of observations in the table using the default natural sorting:</p>

<pre>&gt;&gt;&gt; new_table = table.sort(axis='observation')
&gt;&gt;&gt; print(new_table)
# Constructed from biom file
#OTU ID S2  S1  S3
O1  1.0 3.0 0.0
O2  1.0 0.0 4.0
</pre>
<p>Sort the samples in reverse order using a custom sort function:</p>

<pre>&gt;&gt;&gt; sort_f = lambda x: list(sorted(x, reverse=True))
&gt;&gt;&gt; new_table = table.sort(sort_f=sort_f)
&gt;&gt;&gt; print(new_table)
# Constructed from biom file
#OTU ID S3  S2  S1
O2  4.0 1.0 0.0
O1  0.0 1.0 3.0
</pre><h3>biom.table.Table.sort_order</h3> <dl> 
<dt><b>Table.sort_order(order, axis='sample')</b></dt> 
<dd>Return a new table with <i>axis</i> in <i>order</i></dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>order</b> (iterable)</dt> 
<dd>The desired order for axis</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>A table where the observations or samples are sorted according to <i>order</i></dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[1, 0, 4], [1, 3, 0]])
&gt;&gt;&gt; table = Table(data, ['O2', 'O1'], ['S2', 'S1', 'S3'])
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S2  S1  S3
O2  1.0 0.0 4.0
O1  1.0 3.0 0.0
</pre>
<p>Sort the table using a list of samples:</p>

<pre>&gt;&gt;&gt; sorted_table = table.sort_order(['S2', 'S3', 'S1'])
&gt;&gt;&gt; print(sorted_table)
# Constructed from biom file
#OTU ID S2      S3      S1
O2      1.0     4.0     0.0
O1      1.0     0.0     3.0
</pre>
<p>Additionally you could sort the table's observations:</p>

<pre>&gt;&gt;&gt; sorted_table = table.sort_order(['O1', 'O2'], axis=&quot;observation&quot;)
&gt;&gt;&gt; print(sorted_table)
# Constructed from biom file
#OTU ID S2      S1      S3
O1      1.0     3.0     0.0
O2      1.0     0.0     4.0
</pre><h3>biom.table.Table.subsample</h3> <dl> 
<dt><b>Table.subsample(n, axis='sample', by_id=False, with_replacement=False, seed=None)</b></dt> 
<dd>Randomly subsample without replacement.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>n</b> (int)</dt> 
<dd>Number of items to subsample from <i>counts</i>.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to sample over</dd> 
<dt><b>by_id</b> (boolean, optional)</dt> 
<dd>If <i>False</i>, the subsampling is based on the counts contained in the matrix (e.g., rarefaction). If <i>True</i>, the subsampling is based on the IDs (e.g., fetch a random subset of samples). Default is <i>False</i>.</dd> 
<dt><b>with_replacement</b> (boolean, optional)</dt> 
<dd>If <i>False</i> (default), subsample without replacement. If <i>True</i>, resample with replacement via the multinomial distribution. Should not be <i>True</i> if <i>by_id</i> is <i>True</i>. Important: If <i>True</i>, samples with a sum below <i>n</i> are retained.</dd> 
<dt><b>seed</b> (int, optional)</dt> 
<dd>If provided, set the numpy random seed with this value</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>A subsampled version of self</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>ValueError</b></dt> 

</dl> <ul> <li>If <i>n</i> is less than zero.</li> <li>If <i>by_id</i> and <i>with_replacement</i> are both True.</li>
</ul>
<p>Notes</p>
<p>If subsampling is performed without replacement, vectors with a sum less than <i>n</i> are omitted from the result. This condition is not held when operating with replacement.</p>
<p>This code assumes absolute abundance if <i>by_id</i> is False.</p>
<p>If subsampling with replacement, <i>np.ceil</i> is applied prior to calculating p-values to ensure that low-abundance features have a chance to be sampled.</p>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; table = Table(np.array([[0, 2, 3], [1, 0, 2]]), ['O1', 'O2'],
...               ['S1', 'S2', 'S3'])
</pre>
<p>Subsample 1 item over the sample axis by value (e.g., rarefaction):</p>

<pre>&gt;&gt;&gt; print(table.subsample(1).sum(axis='sample'))
[ 1.  1.  1.]
</pre>
<p>Subsample 2 items over the sample axis, note that 'S1' is filtered out:</p>

<pre>&gt;&gt;&gt; ss = table.subsample(2)
&gt;&gt;&gt; print(ss.sum(axis='sample'))
[ 2.  2.]
&gt;&gt;&gt; print(ss.ids())
['S2' 'S3']
</pre>
<p>Subsample by IDs over the sample axis. For this example, we're going to randomly select 2 samples and do this 100 times, and then print out the set of IDs observed.</p>

<pre>&gt;&gt;&gt; ids = set([tuple(table.subsample(2, by_id=True).ids())
...            for i in range(100)])
&gt;&gt;&gt; print(sorted(ids))
[('S1', 'S2'), ('S1', 'S3'), ('S2', 'S3')]
</pre><h3>biom.table.Table.sum</h3> <dl> 
<dt><b>Table.sum(axis='whole')</b></dt> 
<dd>Returns the sum by axis</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>axis</b> ({'whole', 'sample', 'observation'}, optional)</dt> 
<dd>The axis on which to operate.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>numpy.array or float</b></dt> 
<dd>If <i>axis</i> is &quot;whole&quot;, returns an float representing the whole table sum. If <i>axis</i> is either &quot;sample&quot; or &quot;observation&quot;, returns a numpy.array that holds a sum for each sample or observation, respectively.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Add all values in the table:</p>

<pre>&gt;&gt;&gt; table.sum()
array(47.0)
</pre>
<p>Add all values per sample:</p>

<pre>&gt;&gt;&gt; table.sum(axis='sample')
array([  1.,  3.,  43.])
</pre>
<p>Add all values per observation:</p>

<pre>&gt;&gt;&gt; table.sum(axis='observation')
array([  1.,  46.])
</pre><h3>biom.table.Table.to_anndata</h3> <dl> 
<dt><b>Table.to_anndata(dense=False, dtype='float32', transpose=True)</b></dt> 
<dd>Convert Table to AnnData format</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>If True, set adata.X as np.ndarray instead of sparse matrix.</dd> 
<dt><b>dtype: str, optional</b></dt> 
<dd>dtype used for storage in anndata object.</dd> 
<dt><b>tranpose: bool, optional</b></dt> 
<dd>If True, transpose the anndata so that observations are columns</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>anndata.AnnData</b></dt> 
<dd>AnnData with matrix data and associated observation and sample metadata.</dd>
</dl>
<p>Notes</p>
<p>Nested metadata are not included.</p>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; adata = example_table.to_anndata()
&gt;&gt;&gt; adata
AnnData object with n_obs × n_vars = 3 × 2
    obs: 'environment'
    var: 'taxonomy_0', 'taxonomy_1'
</pre><h3>biom.table.Table.to_dataframe</h3> <dl> 
<dt><b>Table.to_dataframe(dense=False)</b></dt> 
<dd>Convert matrix data to a Pandas SparseDataFrame or DataFrame</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>dense</b> (bool, optional)</dt> 
<dd>If True, return pd.DataFrame instead of pd.SparseDataFrame.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>pd.DataFrame or pd.SparseDataFrame</b></dt> 
<dd>A DataFrame indexed on the observation IDs, with the column names as the sample IDs.</dd>
</dl>
<p>Notes</p>
<p>Metadata are not included.</p>
<p>Examples</p>

<pre>&gt;&gt;&gt; from biom import example_table
&gt;&gt;&gt; df = example_table.to_dataframe()
&gt;&gt;&gt; df
     S1   S2   S3
O1  0.0  1.0  2.0
O2  3.0  4.0  5.0
</pre><h3>biom.table.Table.to_hdf5</h3> <dl> 
<dt><b>Table.to_hdf5(h5grp, generated_by, compress=True, format_fs=None, creation_date=None)</b></dt> 
<dd>Store CSC and CSR in place <p>The resulting structure of this group is below. A few basic definitions, N is the number of observations and M is the number of samples. Data are stored in both compressed sparse row [1] (CSR, for observation oriented operations) and compressed sparse column [2] (CSC, for sample oriented operations).</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>h5grp</b> (<i>h5py.Group</i> or <i>h5py.File</i>)</dt> 
<dd>The HDF5 entity in which to write the BIOM formatted data.</dd> 
<dt><b>generated_by</b> (str)</dt> 
<dd>A description of what generated the table</dd> 
<dt><b>compress</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b> means fields will be compressed with gzip, <b>False</b> means no compression</dd> 
<dt><b>format_fs</b> (dict, optional)</dt> 
<dd>Specify custom formatting functions for metadata fields. This dict is expected to be {'metadata_field': function}, where the function signature is (h5py.Group, str, dict, bool) corresponding to the specific HDF5 group the metadata dataset will be associated with, the category being operated on, the metadata for the entire axis being operated on, and whether to enable compression on the dataset. Anything returned by this function is ignored.</dd> 
<dt><b>creation_date</b> (datetime, optional)</dt> 
<dd>If provided, use this specific datetime on write as the creation timestamp</dd>
</dl>
<p><b>See also:</b></p> <dl> 
<dt><b><b>Table.from_hdf5</b></b></dt> 

</dl>
<p>Notes</p>
<p>This method does not return anything and operates in place on h5grp.</p>
<p>The expected HDF5 group structure is below. An example of an HDF5 file in DDL can be found here [3].</p> <ul> <li>./id : str, an arbitrary ID</li> <li>./type : str, the table type (e.g, OTU table)</li> <li>./format-url : str, a URL that describes the format</li> <li>./format-version : two element tuple of int32, major and minor</li> <li>./generated-by : str, what generated this file</li> <li>./creation-date : str, ISO format</li> <li>./shape : two element tuple of int32, N by M</li> <li>./nnz : int32 or int64, number of non zero elems</li> <li>./observation : Group</li> <li>./observation/ids : (N,) dataset of str or vlen str</li> <li>./observation/matrix : Group</li> <li>./observation/matrix/data : (nnz,) dataset of float64</li> <li>./observation/matrix/indices : (nnz,) dataset of int32</li> <li>./observation/matrix/indptr : (M+1,) dataset of int32</li> <li>./observation/metadata : Group</li> <li>[./observation/metadata/foo] : Optional, (N,) dataset of any valid HDF5 type in index order with IDs.</li> <li>./observation/group-metadata : Group</li> <li>[./observation/group-metadata/foo] : Optional, (?,) dataset of group metadata that relates IDs</li> <li>[./observation/group-metadata/foo.attrs['data_type']] : attribute of the foo dataset that describes contained type (e.g., newick)</li> <li>./sample : Group</li> <li>./sample/ids : (M,) dataset of str or vlen str</li> <li>./sample/matrix : Group</li> <li>./sample/matrix/data : (nnz,) dataset of float64</li> <li>./sample/matrix/indices : (nnz,) dataset of int32</li> <li>./sample/matrix/indptr : (N+1,) dataset of int32</li> <li>./sample/metadata : Group</li> <li>[./sample/metadata/foo] : Optional, (M,) dataset of any valid HDF5 type in index order with IDs.</li> <li>./sample/group-metadata : Group</li> <li>[./sample/group-metadata/foo] : Optional, (?,) dataset of group metadata that relates IDs</li> <li>[./sample/group-metadata/foo.attrs['data_type']] : attribute of the foo dataset that describes contained type (e.g., newick)</li>
</ul>
<p>The '?' character on the dataset size means that it can be of arbitrary length.</p>
<p>The expected structure for each of the metadata datasets is a list of atomic type objects (int, float, str, ...), where the index order of the list corresponds to the index order of the relevant axis IDs. Special metadata fields have been defined, and they are stored in a specific way. Currently, the available special metadata fields are:</p> <ul> <li>taxonomy: (N, ?) dataset of str or vlen str</li> <li>KEGG_Pathways: (N, ?) dataset of str or vlen str</li> <li>collapsed_ids: (N, ?) dataset of str or vlen str</li>
</ul>
<p>References</p>
<dl> 
<dt>[1]</dt> 
<dd>&lt;http://docs.scipy.org/doc/scipy-0.13.0/reference/generated/scipy.sparse.csr_matrix.html&gt;</dd> 
<dt>[2]</dt> 
<dd>&lt;http://docs.scipy.org/doc/scipy-0.13.0/reference/generated/scipy.sparse.csc_matrix.html&gt;</dd> 
<dt>[3]</dt> 
<dd>&lt;http://biom-format.org/documentation/format_versions/biom-2.1.html&gt; <p>Examples</p>  <pre>&gt;&gt;&gt; from biom.util import biom_open
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; from numpy import array
&gt;&gt;&gt; t = Table(array([[1, 2], [3, 4]]), ['a', 'b'], ['x', 'y'])
&gt;&gt;&gt; with biom_open('foo.biom', 'w') as f:
...     t.to_hdf5(f, &quot;example&quot;)
    </pre> </dd>
</dl><h3>biom.table.Table.to_json</h3> <dl> 
<dt><b>Table.to_json(generated_by, direct_io=None, creation_date=None)</b></dt> 
<dd>Returns a JSON string representing the table in BIOM format.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>generated_by</b> (str)</dt> 
<dd>a string describing the software used to build the table</dd> 
<dt><b>direct_io</b> (file or file-like object, optional)</dt> 
<dd>Defaults to <b>None</b>. Must implementing a <b>write</b> function. If <i>direct_io</i> is not <b>None</b>, the final output is written directly to <i>direct_io</i> during processing.</dd> 
<dt><b>creation_date</b> (datetime, optional)</dt> 
<dd>If provided, use this datetime as the creation date on write.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>str</b></dt> 
<dd>A JSON-formatted string representing the biom table</dd>
</dl>
<h3>biom.table.Table.to_tsv</h3> <dl> 
<dt><b>Table.to_tsv(header_key=None, header_value=None, metadata_formatter=&lt;class 'str'&gt;, observation_column_name='#OTU ID', direct_io=None)</b></dt> 
<dd>Return self as a string in tab delimited form <p>Default <b>str</b> output for the <b>Table</b> is just row/col ids and table data without any metadata</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>header_key</b> (str or <b>None</b>, optional)</dt> 
<dd>Defaults to <b>None</b></dd> 
<dt><b>header_value</b> (str or <b>None</b>, optional)</dt> 
<dd>Defaults to <b>None</b></dd> 
<dt><b>metadata_formatter</b> (function, optional)</dt> 
<dd>Defaults to <b>str</b>. a function which takes a metadata entry and returns a formatted version that should be written to file</dd> 
<dt><b>observation_column_name</b> (str, optional)</dt> 
<dd>Defaults to &quot;#OTU ID&quot;. The name of the first column in the output table, corresponding to the observation IDs.</dd> 
<dt><b>direct_io</b> (file or file-like object, optional)</dt> 
<dd>Defaults to <b>None</b>. Must implement a <b>write</b> function. If <i>direct_io</i> is not <b>None</b>, the final output is written directly to <i>direct_io</i> during processing.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>str</b></dt> 
<dd>tab delimited representation of the Table</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 BIOM table, with observation metadata and no sample metadata:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'foo': 'bar'}, {'x': 'y'}], None)
&gt;&gt;&gt; print(table.to_tsv())
# Constructed from biom file
#OTU ID S1      S2      S3
O1      0.0     0.0     1.0
O2      1.0     3.0     42.0
&gt;&gt;&gt; with open(&quot;result.tsv&quot;, &quot;w&quot;) as f:
        table.to_tsv(direct_io=f)
</pre><h3>biom.table.Table.transform</h3> <dl> 
<dt><b>Table.transform(f, axis='sample', inplace=True)</b></dt> 
<dd>Iterate over <i>axis</i>, applying a function <i>f</i> to each vector. <p>Only non null values can be modified and the density of the table can't increase. However, zeroing values is fine.</p> </dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>f</b> (function(data, id, metadata) -&gt; new data)</dt> 
<dd>A function that takes three values: an array of nonzero values corresponding to each observation or sample, an observation or sample id, and an observation or sample metadata entry. It must return an array of transformed values that replace the original values.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>The axis to operate on. Can be &quot;sample&quot; or &quot;observation&quot;.</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>Defaults to <b>True</b>. Whether to return a new table or modify itself.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>biom.Table</b></dt> 
<dd>Returns itself if <i>inplace</i>, else returns a new transformed table.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd>
</dl>
<p>Examples</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
</pre>
<p>Create a 2x3 table</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'],
...               [{'foo': 'bar'}, {'x': 'y'}], None)
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 0.0 1.0
O2  1.0 3.0 42.0
</pre>
<p>Create a transform function</p>

<pre>&gt;&gt;&gt; f = lambda data, id_, md: data / 2
</pre>
<p>Transform to a new table on samples</p>

<pre>&gt;&gt;&gt; table2 = table.transform(f, 'sample', False)
&gt;&gt;&gt; print(table2)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 0.0 0.5
O2  0.5 1.5 21.0
</pre>
<p><i>table</i> hasn't changed</p>

<pre>&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 0.0 1.0
O2  1.0 3.0 42.0
</pre>
<p>Tranform in place on observations</p>

<pre>&gt;&gt;&gt; table3 = table.transform(f, 'observation', True)
</pre>
<p><i>table</i> is different now</p>

<pre>&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 0.0 0.5
O2  0.5 1.5 21.0
</pre>
<p>but the table returned (<i>table3</i>) is the same as <i>table</i></p>

<pre>&gt;&gt;&gt; print(table3)
# Constructed from biom file
#OTU ID S1  S2  S3
O1  0.0 0.0 0.5
O2  0.5 1.5 21.0
</pre><h3>biom.table.Table.transpose</h3> <dl> 
<dt><b>Table.transpose()</b></dt> 
<dd>Transpose the contingency table <p>The returned table will be an entirely new table, including copies of the (transposed) data, sample/observation IDs and metadata.</p> </dd>
</dl> <dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>Return a new table that is the transpose of caller table.</dd>
</dl>
<h3>biom.table.Table.update_ids</h3> <dl> 
<dt><b>Table.update_ids(id_map, axis='sample', strict=True, inplace=True)</b></dt> 
<dd>Update the ids along the given axis.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <dl> 
<dt><b>id_map</b> (dict)</dt> 
<dd>Mapping of old to new ids. All keys and values in this dict should be strings.</dd> 
<dt><b>axis</b> ({'sample', 'observation'}, optional)</dt> 
<dd>Axis to search for <i>id</i>. Defaults to 'sample'</dd> 
<dt><b>strict</b> (bool, optional)</dt> 
<dd>If <b>True</b>, raise an error if an id is present in the given axis but is not a key in <b>id_map</b>. If False, retain old identifier for ids that are present in the given axis but are not keys in <b>id_map</b>.</dd> 
<dt><b>inplace</b> (bool, optional)</dt> 
<dd>If <b>True</b> the ids are updated in <b>self</b>; if <b>False</b> the ids are updated in a new table is returned.</dd>
</dl>
<dl> 
<dt><b>Returns</b></dt> 

</dl> <dl> 
<dt><b>Table</b></dt> 
<dd>Table object where ids have been updated.</dd>
</dl>
<dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>UnknownAxisError</b></dt> 
<dd>If provided an unrecognized axis.</dd> 
<dt><b>TableException</b></dt> 
<dd>If an id from <b>self</b> is not in <b>id_map</b> and <b>strict</b> is <b>True</b>.</dd>
</dl>
<p>Examples</p>
<p>Create a 2x3 BIOM table:</p>

<pre>&gt;&gt;&gt; data = np.asarray([[0, 0, 1], [1, 3, 42]])
&gt;&gt;&gt; table = Table(data, ['O1', 'O2'], ['S1', 'S2', 'S3'])
</pre>
<p>Define a mapping of old to new sample ids:</p>

<pre>&gt;&gt;&gt; id_map = {'S1':'s1.1', 'S2':'s2.2', 'S3':'s3.3'}
</pre>
<p>Get the ids along the sample axis in the table:</p>

<pre>&gt;&gt;&gt; print(table.ids(axis='sample'))
['S1' 'S2' 'S3']
</pre>
<p>Update the sample ids and get the ids along the sample axis in the updated table:</p>

<pre>&gt;&gt;&gt; updated_table = table.update_ids(id_map, axis='sample')
&gt;&gt;&gt; print(updated_table.ids(axis='sample'))
['s1.1' 's2.2' 's3.3']
</pre><dl> 
<dt><b>Raises</b></dt> 

</dl> <dl> 
<dt><b>TableException</b></dt> 
<dd>When an invalid table type is provided.</dd>
</dl>
<p>Notes</p>
<p>Allowed table types are None, &quot;OTU table&quot;, &quot;Pathway table&quot;, &quot;Function table&quot;, &quot;Ortholog table&quot;, &quot;Gene table&quot;, &quot;Metabolite table&quot;, &quot;Taxon table&quot;</p>
<p>References</p>
<dl> 
<dt>[1]</dt> 
<dd>&lt;http://biom-format.org/documentation/biom_format.html&gt;</dd> 
<dt>[2]</dt> 
<dd>D. McDonald, et al. &quot;The Biological Observation Matrix (BIOM) format or: how I learned to stop worrying and love the ome-ome&quot; GigaScience 2012 1:7</dd>
</dl><h3>Examples</h3>
<p>First, let's create a toy table to play around with. For this example, we're going to construct a 10x4 <i>Table</i>, or one that has 10 observations and 4 samples. Each observation and sample will be given an arbitrary but unique name. We'll also add on some metadata.</p>

<pre>&gt;&gt;&gt; import numpy as np
&gt;&gt;&gt; from biom.table import Table
&gt;&gt;&gt; data = np.arange(40).reshape(10, 4)
&gt;&gt;&gt; sample_ids = ['S%d' % i for i in range(4)]
&gt;&gt;&gt; observ_ids = ['O%d' % i for i in range(10)]
&gt;&gt;&gt; sample_metadata = [{'environment': 'A'}, {'environment': 'B'},
...                    {'environment': 'A'}, {'environment': 'B'}]
&gt;&gt;&gt; observ_metadata = [{'taxonomy': ['Bacteria', 'Firmicutes']},
...                    {'taxonomy': ['Bacteria', 'Firmicutes']},
...                    {'taxonomy': ['Bacteria', 'Proteobacteria']},
...                    {'taxonomy': ['Bacteria', 'Proteobacteria']},
...                    {'taxonomy': ['Bacteria', 'Proteobacteria']},
...                    {'taxonomy': ['Bacteria', 'Bacteroidetes']},
...                    {'taxonomy': ['Bacteria', 'Bacteroidetes']},
...                    {'taxonomy': ['Bacteria', 'Firmicutes']},
...                    {'taxonomy': ['Bacteria', 'Firmicutes']},
...                    {'taxonomy': ['Bacteria', 'Firmicutes']}]
&gt;&gt;&gt; table = Table(data, observ_ids, sample_ids, observ_metadata,
...               sample_metadata, table_id='Example Table')
</pre>
<p>Now that we have a table, let's explore it at a high level first.</p>

<pre>&gt;&gt;&gt; table
10 x 4 &lt;class 'biom.table.Table'&gt; with 39 nonzero entries (97% dense)
&gt;&gt;&gt; print(table)
# Constructed from biom file
#OTU ID S0  S1  S2  S3
O0  0.0 1.0 2.0 3.0
O1  4.0 5.0 6.0 7.0
O2  8.0 9.0 10.0    11.0
O3  12.0    13.0    14.0    15.0
O4  16.0    17.0    18.0    19.0
O5  20.0    21.0    22.0    23.0
O6  24.0    25.0    26.0    27.0
O7  28.0    29.0    30.0    31.0
O8  32.0    33.0    34.0    35.0
O9  36.0    37.0    38.0    39.0
&gt;&gt;&gt; print(table.ids())
['S0' 'S1' 'S2' 'S3']
&gt;&gt;&gt; print(table.ids(axis='observation'))
['O0' 'O1' 'O2' 'O3' 'O4' 'O5' 'O6' 'O7' 'O8' 'O9']
&gt;&gt;&gt; print(table.nnz)  # number of nonzero entries
39
</pre>
<p>While it's fun to just poke at the table, let's dig deeper. First, we're going to convert <i>table</i> into relative abundances (within each sample), and then filter <i>table</i> to just the samples associated with environment 'A'. The filtering gets fancy: we can pass in an arbitrary function to determine what samples we want to keep. This function must accept a sparse vector of values, the corresponding ID and the corresponding metadata, and should return <b>True</b> or <b>False</b>, where <b>True</b> indicates that the vector should be retained.</p>

<pre>&gt;&gt;&gt; normed = table.norm(axis='sample', inplace=False)
&gt;&gt;&gt; filter_f = lambda values, id_, md: md['environment'] == 'A'
&gt;&gt;&gt; env_a = normed.filter(filter_f, axis='sample', inplace=False)
&gt;&gt;&gt; print(env_a)
# Constructed from biom file
#OTU ID S0  S2
O0  0.0 0.01
O1  0.0222222222222 0.03
O2  0.0444444444444 0.05
O3  0.0666666666667 0.07
O4  0.0888888888889 0.09
O5  0.111111111111  0.11
O6  0.133333333333  0.13
O7  0.155555555556  0.15
O8  0.177777777778  0.17
O9  0.2 0.19
</pre>
<p>But, what if we wanted individual tables per environment? While we could just perform some fancy iteration, we can instead just rely on <i>Table.partition</i> for these operations. <i>partition</i>, like <i>filter</i>, accepts a function. However, the <i>partition</i> method only passes the corresponding ID and metadata to the function. The function should return what partition the data are a part of. Within this example, we're also going to sum up our tables over the partitioned samples. Please note that we're using the original table (ie, not normalized) here.</p>

<pre>&gt;&gt;&gt; part_f = lambda id_, md: md['environment']
&gt;&gt;&gt; env_tables = table.partition(part_f, axis='sample')
&gt;&gt;&gt; for partition, env_table in env_tables:
...     print(partition, env_table.sum('sample'))
A [ 180.  200.]
B [ 190.  210.]
</pre>
<p>For this last example, and to highlight a bit more functionality, we're going to first transform the table such that all multiples of three will be retained, while all non-multiples of three will get set to zero. Following this, we'll then collpase the table by taxonomy, and then convert the table into presence/absence data.</p>
<p>First, let's setup the transform. We're going to define a function that takes the modulus of every value in the vector, and see if it is equal to zero. If it is equal to zero, we'll keep the value, otherwise we'll set the value to zero.</p>

<pre>&gt;&gt;&gt; transform_f = lambda v,i,m: np.where(v % 3 == 0, v, 0)
&gt;&gt;&gt; mult_of_three = tform = table.transform(transform_f, inplace=False)
&gt;&gt;&gt; print(mult_of_three)
# Constructed from biom file
#OTU ID S0  S1  S2  S3
O0  0.0 0.0 0.0 3.0
O1  0.0 0.0 6.0 0.0
O2  0.0 9.0 0.0 0.0
O3  12.0    0.0 0.0 15.0
O4  0.0 0.0 18.0    0.0
O5  0.0 21.0    0.0 0.0
O6  24.0    0.0 0.0 27.0
O7  0.0 0.0 30.0    0.0
O8  0.0 33.0    0.0 0.0
O9  36.0    0.0 0.0 39.0
</pre>
<p>Next, we're going to collapse the table over the phylum level taxon. To do this, we're going to define a helper variable for the index position of the phylum (see the construction of the table above). Next, we're going to pass this to <i>Table.collapse</i>, and since we want to collapse over the observations, we'll need to specify 'observation' as the axis.</p>

<pre>&gt;&gt;&gt; phylum_idx = 1
&gt;&gt;&gt; collapse_f = lambda id_, md: '; '.join(md['taxonomy'][:phylum_idx + 1])
&gt;&gt;&gt; collapsed = mult_of_three.collapse(collapse_f, axis='observation')
&gt;&gt;&gt; print(collapsed)
# Constructed from biom file
#OTU ID S0  S1  S2  S3
Bacteria; Firmicutes  7.2 6.6 7.2 8.4
Bacteria; Proteobacteria  4.0 3.0 6.0 5.0
Bacteria; Bacteroidetes   12.0    10.5    0.0 13.5
</pre>
<p>Finally, let's convert the table to presence/absence data.</p>

<pre>&gt;&gt;&gt; pa = collapsed.pa()
&gt;&gt;&gt; print(pa)
# Constructed from biom file
#OTU ID S0  S1  S2  S3
Bacteria; Firmicutes  1.0 1.0 1.0 1.0
Bacteria; Proteobacteria  1.0 1.0 1.0 1.0
Bacteria; Bacteroidetes   1.0 1.0 0.0 1.0
</pre> <h3>Converting between file formats</h3> <dl> 
<dt><b>The <b>convert</b> command in the biom-format project can be used to convert between biom and tab-delimited table formats. This is useful for several reasons:</b></dt> 

</dl> <ul> <li>converting biom format tables to tab-delimited tables for easy viewing in programs such as Excel</li> <li>converting between sparse and dense biom formats (note: dense is only supported in biom-format 1.0.0)</li>
</ul>
<p><b>Note:</b></p> <p>The tab-delimited tables are commonly referred to as the <i>classic format</i> tables, while BIOM formatted tables are referred to as <i>biom tables</i>.</p><h3>General usage examples</h3>
<p>Convert a tab-delimited table to a HDF5 or JSON biom format. Note that you <i>must</i> specify the type of table here:</p> 
<pre>biom convert -i table.txt -o table.from_txt_json.biom --table-type=&quot;OTU table&quot; --to-json
biom convert -i table.txt -o table.from_txt_hdf5.biom --table-type=&quot;OTU table&quot; --to-hdf5
</pre>
<p>Convert biom format to tab-delimited table format:</p> 
<pre>biom convert -i table.biom -o table.from_biom.txt --to-tsv
</pre>
<p>Convert biom format to classic format, including the <b>taxonomy</b> observation metadata as the last column of the classic format table. Because the BIOM format can support an arbitrary number of observation (or sample) metadata entries, and the classic format can support only a single observation metadata entry, you must specify which of the observation metadata entries you want to include in the output table:</p> 
<pre>biom convert -i table.biom -o table.from_biom_w_taxonomy.txt --to-tsv --header-key taxonomy
</pre>
<p>Convert biom format to classic format, including the <b>taxonomy</b> observation metadata as the last column of the classic format table, but renaming that column as <b>ConsensusLineage</b>. This is useful when using legacy tools that require a specific name for the observation metadata column.:</p> 
<pre>biom convert -i table.biom -o table.from_biom_w_consensuslineage.txt --to-tsv --header-key taxonomy --output-metadata-id &quot;ConsensusLineage&quot;
</pre>
<h3>Special case usage examples</h3> <h3>Round-tripping between biom and tsv</h3>
<p>In specific cases, see this comment &lt;https://groups.google.com/forum/#!msg/qiime-forum/fSPGQff2IEw/UdjtYaLJCecJ&gt;, it is still useful to convert our biom table to tsv so we can open in Excel, make some changes to the file and then convert back to biom. For this cases you should follow this steps:</p> <dl> 
<dt>•</dt> 
<dd>Convert from biom to txt:</dd>
</dl> 
<pre>biom convert -i otu_table.biom -o otu_table.txt --to-tsv --header-key taxonomy
</pre>
<ul> <li>Make your changes in Excel.</li> <li>Convert back to biom:</li>
</ul> 
<pre>biom convert -i otu_table.txt -o new_otu_table.biom --to-hdf5 --table-type=&quot;OTU table&quot; --process-obs-metadata taxonomy
</pre>
<h3>Converting QIIME 1.4.0 and earlier OTU tables to BIOM format</h3>
<p>If you are converting a QIIME 1.4.0 or earlier OTU table to BIOM format, there are a few steps to go through. First, for convenience, you might want to rename the <b>ConsensusLineage</b> column <b>taxonomy</b>. You can do this with the following command:</p> 
<pre>sed 's/Consensus Lineage/ConsensusLineage/' &lt; otu_table.txt | sed 's/ConsensusLineage/taxonomy/' &gt; otu_table.taxonomy.txt
</pre>
<p>Then, you'll want to perform the conversion including a step to convert the taxonomy <i>string</i> from the classic OTU table to a taxonomy <i>list</i>, as it's represented in QIIME 1.4.0-dev and later:</p> 
<pre>biom convert -i otu_table.taxonomy.txt -o otu_table.from_txt.biom --table-type=&quot;OTU table&quot; --process-obs-metadata taxonomy --to-hdf5
</pre>
<h3>Adding sample and observation metadata to biom files</h3>
<p>Frequently you'll have an existing BIOM file and want to add sample and/or observation metadata to it. For samples, metadata is frequently environmental or technical details about your samples: the subject that a sample was collected from, the pH of the sample, the PCR primers used to amplify DNA from the samples, etc. For observations, metadata is frequently a categorization of the observation: the taxonomy of an OTU, or the EC hierarchy of a gene. You can use the <b>biom add-metadata</b> command to add this information to an existing BIOM file.</p>
<p>To get help with <b>add-metadata</b> you can call:</p> 
<pre>biom add-metadata -h
</pre>
<p>This command takes a BIOM file, and corresponding sample and/or observation mapping files. The following examples are used in the commands below. You can find these files in the <b>biom-format/examples</b> directory.</p>
<p>Your BIOM file might look like the following:</p> 
<pre>{
    &quot;id&quot;:null,
    &quot;format&quot;: &quot;1.0.0&quot;,
    &quot;format_url&quot;: &quot;http://biom-format.org&quot;,
    &quot;type&quot;: &quot;OTU table&quot;,
    &quot;generated_by&quot;: &quot;some software package&quot;,
    &quot;date&quot;: &quot;2011-12-19T19:00:00&quot;,
    &quot;rows&quot;:[
            {&quot;id&quot;:&quot;GG_OTU_1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;GG_OTU_5&quot;, &quot;metadata&quot;:null}
        ],
    &quot;columns&quot;: [
            {&quot;id&quot;:&quot;Sample1&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample2&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample3&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample4&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample5&quot;, &quot;metadata&quot;:null},
            {&quot;id&quot;:&quot;Sample6&quot;, &quot;metadata&quot;:null}
        ],
    &quot;matrix_type&quot;: &quot;sparse&quot;,
    &quot;matrix_element_type&quot;: &quot;int&quot;,
    &quot;shape&quot;: [5, 6],
    &quot;data&quot;:[[0,2,1],
            [1,0,5],
            [1,1,1],
            [1,3,2],
            [1,4,3],
            [1,5,1],
            [2,2,1],
            [2,3,4],
            [2,5,2],
            [3,0,2],
            [3,1,1],
            [3,2,1],
            [3,5,1],
            [4,1,1],
            [4,2,1]
           ]
}
</pre>
<p>A sample metadata mapping file could then look like the following. Notice that there is an extra sample in here with respect to the above BIOM table. Any samples in the mapping file that are not in the BIOM file are ignored.</p> 
<pre>#SampleID       BarcodeSequence DOB
# Some optional
# comment lines...
Sample1 AGCACGAGCCTA    20060805
Sample2 AACTCGTCGATG    20060216
Sample3 ACAGACCACTCA    20060109
Sample4 ACCAGCGACTAG    20070530
Sample5 AGCAGCACTTGT    20070101
Sample6 AGCAGCACAACT    20070716
</pre>
<p>An observation metadata mapping file might look like the following. Notice that there is an extra observation in here with respect to the above BIOM table. Any observations in the mapping file that are not in the BIOM file are ignored.</p> 
<pre>#OTUID  taxonomy        confidence
# Some optional
# comment lines
GG_OTU_0        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__       0.980
GG_OTU_1        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        0.665
GG_OTU_2        Root;k__Bacteria        0.980
GG_OTU_3        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        1.000
GG_OTU_4        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        0.842
GG_OTU_5        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        1.000
</pre>
<h3>Adding metadata</h3>
<p>To add sample metadata to a BIOM file, you can run the following:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_smd.biom --sample-metadata-fp sam_md.txt
</pre>
<p>To add observation metadata to a BIOM file, you can run the following:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_omd.biom --observation-metadata-fp obs_md.txt
</pre>
<p>You can also combine these in a single command to add both observation and sample metadata:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_md.biom --observation-metadata-fp obs_md.txt --sample-metadata-fp sam_md.txt
</pre>
<p>In the last case, the resulting BIOM file will look like the following:</p> 
<pre>{
    &quot;columns&quot;: [
        {
            &quot;id&quot;: &quot;Sample1&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCACGAGCCTA&quot;,
                &quot;DOB&quot;: &quot;20060805&quot;
            }
        },
        {
            &quot;id&quot;: &quot;Sample2&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AACTCGTCGATG&quot;,
                &quot;DOB&quot;: &quot;20060216&quot;
            }
        },
        {
            &quot;id&quot;: &quot;Sample3&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;ACAGACCACTCA&quot;,
                &quot;DOB&quot;: &quot;20060109&quot;
            }
        },
        {
            &quot;id&quot;: &quot;Sample4&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;ACCAGCGACTAG&quot;,
                &quot;DOB&quot;: &quot;20070530&quot;
            }
        },
        {
            &quot;id&quot;: &quot;Sample5&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCAGCACTTGT&quot;,
                &quot;DOB&quot;: &quot;20070101&quot;
            }
        },
        {
            &quot;id&quot;: &quot;Sample6&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCAGCACAACT&quot;,
                &quot;DOB&quot;: &quot;20070716&quot;
            }
        }
    ],
    &quot;data&quot;: [
        [0, 2, 1.0],
        [1, 0, 5.0],
        [1, 1, 1.0],
        [1, 3, 2.0],
        [1, 4, 3.0],
        [1, 5, 1.0],
        [2, 2, 1.0],
        [2, 3, 4.0],
        [2, 5, 2.0],
        [3, 0, 2.0],
        [3, 1, 1.0],
        [3, 2, 1.0],
        [3, 5, 1.0],
        [4, 1, 1.0],
        [4, 2, 1.0]
    ],
    &quot;date&quot;: &quot;2012-12-11T07:36:15.467843&quot;,
    &quot;format&quot;: &quot;Biological Observation Matrix 1.0.0&quot;,
    &quot;format_url&quot;: &quot;http://biom-format.org&quot;,
    &quot;generated_by&quot;: &quot;some software package&quot;,
    &quot;id&quot;: null,
    &quot;matrix_element_type&quot;: &quot;float&quot;,
    &quot;matrix_type&quot;: &quot;sparse&quot;,
    &quot;rows&quot;: [
        {
            &quot;id&quot;: &quot;GG_OTU_1&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: &quot;0.665&quot;,
                &quot;taxonomy&quot;: &quot;Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae&quot;
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_2&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: &quot;0.980&quot;,
                &quot;taxonomy&quot;: &quot;Root;k__Bacteria&quot;
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_3&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: &quot;1.000&quot;,
                &quot;taxonomy&quot;: &quot;Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae&quot;
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_4&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: &quot;0.842&quot;,
                &quot;taxonomy&quot;: &quot;Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae&quot;
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_5&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: &quot;1.000&quot;,
                &quot;taxonomy&quot;: &quot;Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae&quot;
            }
        }
    ],
    &quot;shape&quot;: [5, 6],
    &quot;type&quot;: &quot;OTU table&quot;
}
</pre>
<h3>Processing metadata while adding</h3>
<p>There are some additional parameters you can pass to this command for more complex processing.</p>
<p>You can tell the command to process certain metadata column values as integers (<b>--int-fields</b>), floating point (i.e., decimal or real) numbers (<b>--float-fields</b>), or as hierarchical semicolon-delimited data (<b>--sc-separated</b>).</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_md.biom --observation-metadata-fp obs_md.txt --sample-metadata-fp sam_md.txt --int-fields DOB --sc-separated taxonomy --float-fields confidence
</pre>
<p>Here your resulting BIOM file will look like the following, where <b>DOB</b> values are now integers (compare to the above: they're not quoted now), <b>confidence</b> values are now floating point numbers (again, not quoted now), and <b>taxonomy</b> values are now lists where each entry is a taxonomy level, opposed to above where they appear as a single semi-colon-separated string.</p> 
<pre>{
    &quot;columns&quot;: [
        {
            &quot;id&quot;: &quot;Sample1&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCACGAGCCTA&quot;,
                &quot;DOB&quot;: 20060805
            }
        },
        {
            &quot;id&quot;: &quot;Sample2&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AACTCGTCGATG&quot;,
                &quot;DOB&quot;: 20060216
            }
        },
        {
            &quot;id&quot;: &quot;Sample3&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;ACAGACCACTCA&quot;,
                &quot;DOB&quot;: 20060109
            }
        },
        {
            &quot;id&quot;: &quot;Sample4&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;ACCAGCGACTAG&quot;,
                &quot;DOB&quot;: 20070530
            }
        },
        {
            &quot;id&quot;: &quot;Sample5&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCAGCACTTGT&quot;,
                &quot;DOB&quot;: 20070101
            }
        },
        {
            &quot;id&quot;: &quot;Sample6&quot;,
            &quot;metadata&quot;: {
                &quot;BarcodeSequence&quot;: &quot;AGCAGCACAACT&quot;,
                &quot;DOB&quot;: 20070716
            }
        }
    ],
    &quot;data&quot;: [
        [0, 2, 1.0],
        [1, 0, 5.0],
        [1, 1, 1.0],
        [1, 3, 2.0],
        [1, 4, 3.0],
        [1, 5, 1.0],
        [2, 2, 1.0],
        [2, 3, 4.0],
        [2, 5, 2.0],
        [3, 0, 2.0],
        [3, 1, 1.0],
        [3, 2, 1.0],
        [3, 5, 1.0],
        [4, 1, 1.0],
        [4, 2, 1.0]
    ],
    &quot;date&quot;: &quot;2012-12-11T07:30:29.870689&quot;,
    &quot;format&quot;: &quot;Biological Observation Matrix 1.0.0&quot;,
    &quot;format_url&quot;: &quot;http://biom-format.org&quot;,
    &quot;generated_by&quot;: &quot;some software package&quot;,
    &quot;id&quot;: null,
    &quot;matrix_element_type&quot;: &quot;float&quot;,
    &quot;matrix_type&quot;: &quot;sparse&quot;,
    &quot;rows&quot;: [
        {
            &quot;id&quot;: &quot;GG_OTU_1&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: 0.665,
                &quot;taxonomy&quot;: [&quot;Root&quot;, &quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Clostridiales&quot;, &quot;f__Lachnospiraceae&quot;]
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_2&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: 0.98,
                &quot;taxonomy&quot;: [&quot;Root&quot;, &quot;k__Bacteria&quot;]
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_3&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: 1.0,
                &quot;taxonomy&quot;: [&quot;Root&quot;, &quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Clostridiales&quot;, &quot;f__Lachnospiraceae&quot;]
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_4&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: 0.842,
                &quot;taxonomy&quot;: [&quot;Root&quot;, &quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Clostridiales&quot;, &quot;f__Lachnospiraceae&quot;]
            }
        },
        {
            &quot;id&quot;: &quot;GG_OTU_5&quot;,
            &quot;metadata&quot;: {
                &quot;confidence&quot;: 1.0,
                &quot;taxonomy&quot;: [&quot;Root&quot;, &quot;k__Bacteria&quot;, &quot;p__Firmicutes&quot;, &quot;c__Clostridia&quot;, &quot;o__Clostridiales&quot;, &quot;f__Lachnospiraceae&quot;]
            }
        }
    ],
    &quot;shape&quot;: [5, 6],
    &quot;type&quot;: &quot;OTU table&quot;
}
</pre>
<p>If you have multiple fields that you'd like processed in one of these ways, you can pass a comma-separated list of field names (e.g., <b>--float-fields confidence,pH</b>).</p> <h3>Renaming (or naming) metadata columns while adding</h3>
<p>You can also override the names of the metadata fields provided in the mapping files with the <b>--observation-header</b> and <b>--sample-header</b> parameters. This is useful if you want to rename metadata columns, or if metadata column headers aren't present in your metadata mapping file. If you pass either of these parameters, you must name all columns in order. If there are more columns in the metadata mapping file then there are headers, extra columns will be ignored (so this is also a useful way to select only the first n columns from your mapping file). For example, if you want to rename the <b>DOB</b> column in the sample metadata mapping you could do the following:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_smd.biom --sample-metadata-fp sam_md.txt --sample-header SampleID,BarcodeSequence,DateOfBirth
</pre>
<p>If you have a mapping file without headers such as the following:</p> 
<pre>GG_OTU_0        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__       0.980
GG_OTU_1        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        0.665
GG_OTU_2        Root;k__Bacteria        0.980
GG_OTU_3        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        1.000
GG_OTU_4        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        0.842
GG_OTU_5        Root;k__Bacteria;p__Firmicutes;c__Clostridia;o__Clostridiales;f__Lachnospiraceae        1.000
</pre>
<p>you could name these while adding them as follows:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_omd.biom --observation-metadata-fp obs_md.txt --observation-header OTUID,taxonomy,confidence
</pre>
<p>As a variation on the last command, if you only want to include the <b>taxonomy</b> column and exclude the <b>confidence</b> column, you could run:</p> 
<pre>biom add-metadata -i min_sparse_otu_table.biom -o table.w_omd.biom --observation-metadata-fp obs_md.txt --observation-header OTUID,taxonomy --sc-separated taxonomy
</pre>
<h3>Summarizing BIOM tables</h3>
<p>If you have an existing BIOM file and want to compile a summary of the information in that table, you can use the <b>biom summarize-table</b> command.</p>
<p>To get help with <b>biom summarize-table</b> you can call:</p> 
<pre>biom summarize-table -h
</pre>
<p>This command takes a BIOM file or gzipped BIOM file as input, and will print a summary of the count information on a per-sample basis to the new file specified by the <b>-o</b> parameter. The example file used in the commands below can be found in the <b>biom-format/examples</b> directory.</p> <h3>Summarizing sample data</h3>
<p>To summarize the per-sample data in a BIOM file, you can run:</p> 
<pre>biom summarize-table -i rich_sparse_otu_table.biom -o rich_sparse_otu_table_summary.txt
</pre>
<p>The following information will be written to <b>rich_sparse_otu_table_summary.txt</b>:</p> 
<pre>Num samples: 6
Num observations: 5
Total count: 27
Table density (fraction of non-zero values): 0.500
Counts/sample summary:
 Min: 3.0
 Max: 7.0
 Median: 4.000
 Mean: 4.500
 Std. dev.: 1.500
 Sample Metadata Categories: LinkerPrimerSequence; BarcodeSequence; Description; BODY_SITE
 Observation Metadata Categories: taxonomy
Counts/sample detail:
 Sample5: 3.0
 Sample2: 3.0
 Sample6: 4.0
 Sample3: 4.0
 Sample4: 6.0
 Sample1: 7.0
</pre>
<p>As you can see, general summary information about the table is provided, including the number of samples, the number of observations, the total count (i.e., the sum of all values in the table), and so on, followed by the per-sample counts.</p> <h3>Summarizing sample data qualitatively</h3>
<p>To summarize the per-sample data in a BIOM file qualitatively, where the number of unique observations per sample (rather than the total count of observations per sample) are provided, you can run:</p> 
<pre>biom summarize-table -i rich_sparse_otu_table.biom --qualitative -o rich_sparse_otu_table_qual_summary.txt
</pre>
<p>The following information will be written to <b>rich_sparse_otu_table_qual_summary.txt</b>:</p> 
<pre>Num samples: 6
Num observations: 5
Observations/sample summary:
 Min: 1
 Max: 4
 Median: 2.500
 Mean: 2.500
 Std. dev.: 0.957
 Sample Metadata Categories: LinkerPrimerSequence; BarcodeSequence; Description; BODY_SITE
 Observation Metadata Categories: taxonomy
Observations/sample detail:
 Sample5: 1
 Sample4: 2
 Sample1: 2
 Sample6: 3
 Sample2: 3
</pre>
<h2>THE BIOM FORMAT LICENSE</h2> 
<pre>The BIOM Format project is licensed under the terms of the Modified BSD
License (also known as New or Revised BSD), as follows:
Copyright (c) 2011-2014, The BIOM Format Development Team &lt;gregcaporaso@gmail.com&gt;
All rights reserved.
Redistribution and use in source and binary forms, with or without
modification, are permitted provided that the following conditions are met:
    * Redistributions of source code must retain the above copyright
      notice, this list of conditions and the following disclaimer.
    * Redistributions in binary form must reproduce the above copyright
      notice, this list of conditions and the following disclaimer in the
      documentation and/or other materials provided with the distribution.
    * Neither the name of the BIOM Format Development Team nor the names of its
      contributors may be used to endorse or promote products derived from this
      software without specific prior written permission.
THIS SOFTWARE IS PROVIDED BY THE COPYRIGHT HOLDERS AND CONTRIBUTORS &quot;AS IS&quot; AND
ANY EXPRESS OR IMPLIED WARRANTIES, INCLUDING, BUT NOT LIMITED TO, THE IMPLIED
WARRANTIES OF MERCHANTABILITY AND FITNESS FOR A PARTICULAR PURPOSE ARE
DISCLAIMED. IN NO EVENT SHALL THE BIOM FORMAT DEVELOPMENT TEAM BE LIABLE FOR
ANY DIRECT, INDIRECT, INCIDENTAL, SPECIAL, EXEMPLARY, OR CONSEQUENTIAL DAMAGES
(INCLUDING, BUT NOT LIMITED TO, PROCUREMENT OF SUBSTITUTE GOODS OR SERVICES;
LOSS OF USE, DATA, OR PROFITS; OR BUSINESS INTERRUPTION) HOWEVER CAUSED AND
ON ANY THEORY OF LIABILITY, WHETHER IN CONTRACT, STRICT LIABILITY, OR TORT
(INCLUDING NEGLIGENCE OR OTHERWISE) ARISING IN ANY WAY OUT OF THE USE OF THIS
SOFTWARE, EVEN IF ADVISED OF THE POSSIBILITY OF SUCH DAMAGE.
The following banner should be used in any source code file to indicate the
copyright and license terms:
#-----------------------------------------------------------------------------
# Copyright (c) 2011-2014, The BIOM Format Development Team.
#
# Distributed under the terms of the Modified BSD License.
#
# The full license is in the file COPYING.txt, distributed with this software.
#-----------------------------------------------------------------------------
</pre>
<p>The latest official version of the biom-format project is 2.1.17 and of the BIOM file format is 2.1. Details on the file format can be found here &lt;./documentation/biom_format.html&gt;.</p>
<p>To install the latest release of the <b>biom-format</b> Python package:</p> 
<pre>pip install numpy
pip install biom-format
</pre>
<p>To work with BIOM 2.0+ files:</p> 
<pre>pip install h5py
</pre>
<p>To see a list of all <b>biom</b> commands, run:</p> 
<pre>biom
</pre>
<p>To enable Bash tab completion of <b>biom</b> commands, add the following line to <b>$HOME/.bashrc</b> (if on Linux) or <b>$HOME/.bash_profile</b> (if on Mac OS X):</p> 
<pre>eval &quot;$(_BIOM_COMPLETE=source biom)&quot;
</pre>
<p>You can cite the BIOM format as follows (link &lt;https://academic.oup.com/gigascience/article/1/1/2047-217X-1-7/2656152&gt;):</p>
<pre>The Biological Observation Matrix (BIOM) format or: how I learned to stop worrying and love the ome-ome.
Daniel McDonald, Jose C. Clemente, Justin Kuczynski, Jai Ram Rideout, Jesse Stombaugh, Doug Wendel, Andreas Wilke, Susan Huse, John Hufnagle, Folker Meyer, Rob Knight, and J. Gregory Caporaso.
GigaScience 2012, 1:7. doi:10.1186/2047-217X-1-7</pre>

<p>The biom-format project was conceived of and developed by the QIIME &lt;http://www.qiime.org&gt;, MG-RAST &lt;http://metagenomics.anl.gov&gt;, and VAMPS &lt;http://vamps.mbl.edu/&gt; development groups to support interoperability of our software packages. If you have questions about the biom-format project please post them on the QIIME Forum &lt;http://forum.qiime.org&gt;.</p> <h2>Author</h2>
<p>The BIOM Project</p> <h2>Copyright</h2>
<p>2011-2025 The BIOM Format Development Team</p>
