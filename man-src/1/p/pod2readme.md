---

title: "pod2readme(1)"
name: "pod2readme"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pod2readme/"
description: "pod2readme – Intelligently generate a README file from POD"
---

<p>pod2readme – Intelligently generate a README file from POD</p> <h2>USAGE</h2>
<pre>    pod2readme [-cfho] [long options...] input-file [output-file] [target]
        Intelligently generate a README file from POD
        -t --target     target type (default: 'readme')
        -f --format     output format (default: 'text')
        -b --backup     backup output file
        -o --output     output filename (default based on target)
        -c --stdout     output to stdout (console)
        -F --force      only update if files are changed
        -h --help       print usage and exit
</pre> <h2>SYNOPSIS</h2>
<pre><code>    pod2readme -f markdown lib/MyApp.pm</code></pre><h2>DESCRIPTION</h2>
<p>This utility will use Pod::Readme to extract a <i>README</i> file from a POD document.</p>
<p>It works by extracting and filtering the POD, and then calling the appropriate filter program to convert the POD to another format.</p> <h2>OPTIONS</h2> <h3>&quot;--backup&quot;</h3>
<p>By default, &quot;pod2readme&quot; will back up the output file. To disable this, use the &quot;--no-backup&quot; option.</p> <h3>&quot;--output&quot;</h3>
<p>Specifies the name of the output file. If omitted, it will use the second command line argument, or default to the &quot;--target&quot; plus the corresponding extension of the &quot;--format&quot;.</p>
<p>For all intents, the default is <i>README</i>.</p>
<p>If a format other than &quot;text&quot; is chosen, then the appropriate extension will be added, e.g. for &quot;markdown&quot;, the default output file is <i>README.md</i>.</p> <h3>&quot;--target&quot;</h3>
<p>The target of the filter, which defaults to &quot;readme&quot;.</p> <h3>&quot;--format&quot;</h3>
<p>The output format, which defaults to &quot;text&quot;.</p>
<p>Other supposed formats are &quot;github&quot;, &quot;html&quot;, &quot;latex&quot;, &quot;man&quot;, &quot;markdown&quot;, &quot;pod&quot;, &quot;rtf&quot;, and &quot;xhtml&quot;. You can also use &quot;gfm&quot; instead of &quot;github&quot;. Similary you can use &quot;md&quot; for &quot;markdown&quot;.</p> <h3>&quot;--stdout&quot;</h3>
<p>If enabled, it will output to the console instead of &quot;--output&quot;.</p> <h3>&quot;--force&quot;</h3>
<p>By default, the <i>README</i> will be generated if the source files have been changed. Using &quot;--force&quot; will force the file to be updated.</p>
<p>Note: POD format files will always be updated.</p> <h3>&quot;--help&quot;</h3>
<p>Prints the usage and exits.</p> <h2>SEE ALSO</h2>
<p>pod2text, pod2markdown.</p>
