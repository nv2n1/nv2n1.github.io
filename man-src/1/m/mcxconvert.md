---
title: "mcxconvert(1)"
name: "mcxconvert"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mcxconvert/"
description: "mcx_convert – convert between mcx storage types"
---

<p>mcx_convert – convert between mcx storage types</p> <h2>SYNOPSIS</h2>
<p>mcx convert &lt;matrix-file-in&gt; &lt;matrix-file-out&gt; mcx convert [--write-binary] --cone-to-stack &lt;cat-file-in&gt; &lt;cat-file-out&gt; mcx convert [--write-binary] --stack-to-cone &lt;cat-file-in&gt; &lt;cat-file-out&gt;</p><p>mcxconvert is not in actual fact a program. This manual page documents the behaviour and options of the mcx program when invoked in mode convert. The options -h, --apropos, --version, -set, --nop, -progress &lt;num&gt; are accessible in all mcx modes. They are described in the mcx manual page.</p><p>mcx convert [--cone-to-stack (transform cone file to stack file)] [--stack-to-cone (transform stack file to cone file)] [--write-binary (output native binary format)] [--cat (read and write cat format)] [-cat-max &lt;num&gt; (limit the stack conversion to &lt;num&gt; matrices)]</p><p>In the two-argument invocation without additional arguments, mcx convert converts from the format found in the first file to the other format, i.e. from native interchange to native binary format or the other way around. When querying with the -q option, mcx{convert} will output a one-line synopsis describing the matrix in the argument. The --cone-to-stack and --stack-to-cone options convert between the two types of concatenated output provided by mclcm.</p><h2>DESCRIPTION</h2><p>The <b>mcl</b> libraries make extensive use of matrices. Matrices are used to encode graphs, matrices and clusterings. They can be stored either in interchange or in binary format. The latter is somewhat more efficient in storage and much faster in both reading and writing, but the default is interchange format.</p>
<p>The <b>mcl</b> input routines recognize the type of storage they are dealing with. If you want to convert a matrix to the other storage type, simply specify the file name of the matrix you want to convert. <b>mcx convert</b> will recognize its type, and write the other type to the file specified as the second argument.</p> <h2>OPTIONS</h2><p> <br/> <b>--cone-to-stack</b> (<i>transform cone file to stack file</i>) <br/> This option requires two trailing options, the names of respectively the source cone file and the target stack file. <br/>
</p>
<p> <br/> <b>--stack-to-cone</b> (<i>transform stack file to cone file</i>) <br/> This option requires two trailing options, the names of respectively the source stack file and the target cone file. <br/>
</p>
<p> <br/> <b>--cat</b> (<i>read and write cat format</i>) <br/> <br/>
</p>
<p> <br/> <b>-cat-max</b> &lt;num&gt; (<i>limit the stack conversion to &lt;num&gt; matrices</i>) <br/> <br/>
</p>
<p> <br/> <b>--write-binary</b> (<i>output native binary format</i>) <br/> This option is only useful with either of the options <b>--cone-to-stack</b>, <b>--stack-to-cone</b>, or <b>--cat</b>. <br/>
</p> <h2>AUTHOR</h2><p>Stijn van Dongen.</p> <h2>SEE ALSO</h2><p><b>mcxio(5)</b>, and <b>mclfamily(7)</b> for an overview of all the documentation and the utilities in the mcl family.</p>
