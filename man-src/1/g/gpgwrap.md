---
title: "gpgwrap(1)"
name: "gpgwrap"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gpgwrap/"
description: "gpgwrap – a small wrapper for gpg"
---

<p>gpgwrap – a small wrapper for gpg</p>
 <h2>SYNOPSIS</h2>
<p>gpgwrap -V</p><p>gpgwrap -P [-v] [-i] [-a] [-p &lt;file&gt;]</p><p>gpgwrap -F [-v] [-i] [-a] [-c] [-p &lt;file&gt;] [-o &lt;name&gt;] [--] &lt;file&gt; [&lt;file&gt; ... ]</p><p>gpgwrap [-v] [-i] [-a] [-p &lt;file&gt;] [-o &lt;name&gt;] [--] gpg [gpg options]</p><h2>DESCRIPTION</h2>
<p>The GNU Privacy Guard (<b>gpg</b>) supplies the option --passphrase-fd. This instructs <b>gpg</b> to read the passphrase from the given file descriptor. Usually this file descriptor is opened before <b>gpg</b> is executed via <b><a href="/docs/linux/man/3-execvp/">execvp</a>(3)</b>. Exactly that is what <b>gpgwrap</b> is doing. The passphrase may be passed to <b>gpgwrap</b> in 4 ways:</p> <ul> <li>as file path, whereat the passphrase is stored as plain text in the file</li> <li>it is piped from another program to the stdin of <b>gpgwrap</b></li> <li>through the <b>GPGWRAP_PASSPHRASE</b> environment variable</li> <li><b>gpgwrap</b> prompts for it</li>
</ul> <p>With no precautions the first point undermines the secure infrastructure <b>gpg</b> provides. But in pure batch oriented environments this may be what you want. Otherwise if you are willing to enter passphrases once and don't want them to be stored as plain text in a file <b>gpg-agent</b> is what you are looking for. Another security objection could be the use of the environment variable <b>GPGWRAP_PASSPHRASE</b> which contains the passphrase and may be read by other processes of the same user.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt>-V, --version</dt> 
<dd>Print out version and exit.</dd> 
<dt>-P, --print</dt> 
<dd>Get the passphrase and print it mangled to stdout.</dd> 
<dt>-F, --file</dt> 
<dd>Read <b>gpg</b> commands from the given files. If <i>&lt;file&gt;</i> is - it is read from stdin. Exactly one command per line is expected. The given line is handled in the following way:</dd>
</dl> <ul> <li>In the first place the passphrase is mangled. This means that unusual characters are replaced by their backslash escaped octal numbers.</li> <li>Secondly the mangled passphrase is stored in the environment variable <b>GPGWRAP_PASSPHRASE</b>.</li> <li>&quot;exec gpgwrap -- &quot; is prepended to each line, before the result is passed as argument to &quot;sh -c&quot;.</li>
</ul> <dl> 
<dt>-h, --help</dt> 
<dd>Print out usage information.</dd> 
<dt>-v, --verbose</dt> 
<dd>Increase verbosity level.</dd> 
<dt>-i, --interactive</dt> 
<dd>Always prompt for passphrase (ignores -p and the environment variable).</dd> 
<dt>-a, --ask-twice</dt> 
<dd>Ask twice if prompting for a passphrase.</dd> 
<dt>-c, --check-exit-code</dt> 
<dd>While reading gpg commands from a file, <b>gpgwrap</b> ignores per default the exit code of its child processes. This option enables the check of the exit code. If a child terminates abnormal or with an exit code not equal 0 <b>gpgwrap</b> stops immediately and does return with this exit code. See also section <b>BUGS</b>.</dd> 
<dt>-p <i>&lt;file&gt;</i>, --passphrase-file <i>&lt;file&gt;</i></dt> 
<dd>Read passphrase from <i>&lt;file&gt;</i>. If <i>&lt;file&gt;</i> is - it is read from stdin. The passphrase is expected to be in plain text. If this option is not given the passphrase will be taken either from the environment variable <b>GPGWRAP_PASSPHRASE</b> or it will be prompted on the controlling tty if the environment variable is not set.</dd> 
<dt>-o <i>&lt;name&gt;</i>, --option-name <i>&lt;name&gt;</i></dt> 
<dd>Specify the name of the &quot;--passphrase-fd&quot; option understood by the program to be executed. This is useful if you want to use <b>gpgwrap</b> in combination with other programs than <b>gpg</b>.  </dd>
</dl> <h2>LIMITATIONS</h2>
<p>The given passphrase is subject to several limitations depending on the way it was passed to <b>gpgwrap</b>:</p> <ul> <li>There is a size limitation: the passphrase should be not larger than some kilobytes (examine the source code for the exact limit).</li> <li><b>gpgwrap</b> allows you to use all characters in a passphrase even \000, but this does not mean that <b>gpg</b> will accept it. <b>gpg</b> may reject your passphrase or may only read a part of it, if it contains characters like \012 (in C also known as \n).</li> <li>If you set the environment variable <b>GPGWRAP_PASSPHRASE</b> you should take special care with the backslash character, because <b>gpgwrap</b> uses backslash to escape octal numbers, (see option -F). Therefore write backslash itself as octal number: \134.</li>
</ul>  <h2>EXAMPLES</h2>
<dl> 
<dt>1.</dt> 
<dd> <pre><b>gpgwrap</b> -p /path/to/a/secret/file  \
<b>gpg</b> -c -z 0 --batch --no-tty  \
    --cipher-algo blowfish &lt; infile &gt; outfile
    </pre> Read passphrase from /path/to/a/secret/file and execute <b>gpg</b> to do symmetric encryption of infile and write it to outfile.  </dd> 
<dt>2.</dt> 
<dd> <pre><b>gpgwrap</b> -i -a  \
<b>gpg</b> -c -z 0 --batch --no-tty  \
    --cipher-algo blowfish &lt; infile &gt; outfile
    </pre> Same as above except that <b>gpgwrap</b> prompts twice for the passphrase.  </dd> 
<dt>3.</dt> 
<dd> <pre><b>gpgwrap</b> -F -i - &lt;&lt;EOL
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile1&quot; &gt; &quot;$HOME/outfile1&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile2&quot; &gt; &quot;$HOME/outfile2&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile3&quot; &gt; &quot;$HOME/outfile3&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile4&quot; &gt; &quot;$HOME/outfile4&quot;
EOL
    </pre> <b>gpgwrap</b> prompts for the passphrase and executes four instances of <b>gpg</b> to decrypt the given files.  </dd> 
<dt>4.</dt> 
<dd> <pre><b>GPGWRAP_PASSPHRASE</b>=&quot;mysecretpassphrase&quot;
export <b>GPGWRAP_PASSPHRASE</b>
<b>gpgwrap</b> -F -c -v /tmp/cmdfile1 - /tmp/cmdfile2 &lt;&lt;EOL
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile1&quot; &gt; &quot;$HOME/outfile1&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile2&quot; &gt; &quot;$HOME/outfile2&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile3&quot; &gt; &quot;$HOME/outfile3&quot;
<b>gpg</b> --decrypt --batch --no-tty &lt; &quot;$HOME/infile4&quot; &gt; &quot;$HOME/outfile4&quot;
EOL
    </pre> Same as above except that <b>gpgwrap</b> gets the passphrase via the environment variable, reads commands additionally from other files and checks the exit code of every <b>gpg</b> instance. This means if one <b>gpg</b> command has a non zero exit code, no further commands are executed. Furthermore <b>gpgwrap</b> produces verbose output.  </dd> 
<dt>5.</dt> 
<dd> <pre><b>GPGWRAP_PASSPHRASE</b>=&quot;$(<b>gpgwrap</b> -P -i -a)&quot;
export <b>GPGWRAP_PASSPHRASE</b>
<b>find</b> . -maxdepth 1 -type f |
while read FILE; do
    FILE2=&quot;$FILE.bz2.gpg&quot;
    <b>bzip2</b> -c &quot;$FILE&quot; |
    <b>gpgwrap</b> <b>gpg</b> -c -z 0 --batch --no-tty  \
        --cipher-algo blowfish &gt; &quot;$FILE2&quot; &amp;&amp;
    <b>touch</b> -r &quot;$FILE&quot; &quot;$FILE2&quot; &amp;&amp;
    <b>rm</b> -f &quot;$FILE&quot;
done
    </pre> Read in passphrase, compress all files in the current directory, encrypt them and keep date from original file.  </dd> 
<dt>6.</dt> 
<dd> <pre><b>find</b> . -maxdepth 1 -type f -name '*.bz2.gpg' |
<b>awk</b> '{
    printf(&quot;gpg --decrypt --batch --no-tty --quiet &quot;);
    printf(&quot;--no-secmem-warning &lt; %s\n&quot;, $0);
    }' |
<b>gpgwrap</b> -F -i -c - |
<b>bzip2</b> -d -c - |
<b>grep</b> -i 'data'
    </pre> Decrypt all *.bz2.gpg files in the current directory, decompress them and print out all occurrences of data. If you pipe the result to <b>less</b> you get into trouble because <b>gpgwrap</b> and <b>less</b> try to read from the TTY at the same time. In such a case it is better to use the environment variable to give the passphrase (the example above shows how to do this).  </dd> 
<dt>7.</dt> 
<dd> <pre><b>GPGWRAP_PASSPHRASE</b>=&quot;$(<b>gpgwrap</b> -P -i -a)&quot;
export <b>GPGWRAP_PASSPHRASE</b>
<b>gpgwrap</b> -P |
<b>ssh</b> -C -x -P -l user host &quot;
    <b>GPGWRAP_PASSPHRASE</b>=\&quot;\$(<b>cat</b>)\&quot;
    ...
    &quot;
    </pre> Prompt for a passphrase twice and write it to the <b>GPGWRAP_PASSPHRASE</b> environment variable.  </dd> 
<dt>8.</dt> 
<dd> <pre><b>echo</b> -n &quot;Passphrase: &quot;
<b>stty</b> -echo
read <b>GPGWRAP_PASSPHRASE</b>
<b>echo</b>
<b>stty</b> echo
export <b>GPGWRAP_PASSPHRASE</b>
    </pre> Another way to prompt manually for the passphrase. It was needed in combination with older versions of <b>gpgwrap</b>, because they did not upport -P. Be aware that with this method no automatic conversion to backslash escaped octal numbers takes place.  </dd> 
<dt>9.</dt> 
<dd> <pre><b>echo</b> &quot;mysecretpassphrase&quot; |
<b>gpg</b> --batch --no-tty --passphrase-fd 0  \
    --output outfile --decrypt infile
    </pre> Cheap method to give passphrase to <b>gpg</b> without <b>gpgwrap</b>. Note that you can't use stdin to pass a file to <b>gpg</b>, because stdin is already used for the passphrase.  </dd> 
<dt>10.</dt> 
<dd> <pre><b>gpg</b> --batch --no-tty  \
    --passphrase-fd 3 3&lt; /path/to/a/secret/file  \
    &lt; infile &gt; outfile
    </pre> This is a more advanced method to give the passphrase, it is equivalent to Option -p of <b>gpgwrap</b>. This example should at least work with the bash.  </dd> 
<dt>11.</dt> 
<dd> <pre><b>gpg</b> --batch --no-tty --passphrase-fd 3  \
    3&lt; &lt;(echo &quot;mysecretpassphrase&quot;)  \
    &lt; infile &gt; outfile
    </pre> Like above, but the passphrase is given directly. This example should at least work with the bash.  </dd>
</dl> <h2>BUGS</h2>
<p>In version 0.02 of <b>gpgwrap</b> the exit code of <b>gpg</b> was only returned if <b>gpgwrap</b> read the passphrase from a file. Since version 0.03, only -F omits exit code checking by default, but it can be enabled with -c.</p>
 <h2>SEE ALSO</h2>
<p><b>gpg</b>, <b>gpg-agent</b></p>
 <h2>AUTHOR</h2>
<p>Karsten Scheibler</p>
