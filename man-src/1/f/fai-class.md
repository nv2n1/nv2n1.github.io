---
title: "fai-class(1)"
name: "fai-class"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fai-class/"
description: "fai-class – define classes using files and scripts."
---

<p>fai-class – define classes using files and scripts.</p> <h2>SYNOPSIS</h2>
<pre><code>fai-class [OPTION] DIRECTORY CLASSFILE</code></pre><h2>DESCRIPTION</h2>
<p>This command is only called internally by FAI and not directly by the user.</p>
<p>fai-class executes scripts in DIRECTORY to define classes. All classes are written to CLASSFILE, each class will be placed on a separate line. Use absolute paths for both arguments. All scripts or executables matching &quot;^[0-9][0-9]*&quot; (they start with two digits) are executed in alphabetical order. They can define classes by writing the names of the classes to stdout. Classes can be separated by spaces or written one on a line. All lines that start with a &quot;#&quot; are comment lines and are ignored.</p>
<p>Shell scripts that end in &quot;.sh&quot; are sourced and can define classes by setting the variable $newclasses. This is useful for scripts where you can't control stdout. Variables that are defined in these scripts are available to other scripts in DIRECTORY, but they are not exported to the shell that calls fai-class. Those scripts can define variables by writing definitions to the file $LOGDIR/additional.var, which will be sourced in the following task.</p>
<p>All scripts can define additional classes by writing the classes to the file $LOGDIR/additional-classes. These classes are defined after all scripts are executed. This temporary file will be removed after use.</p>
<p>The order of the classes is important because it defines the priority of the classes from low to high. First, the class DEFAULT is defined, then all scripts are executed to define the classes. After that, the classes from the file $LOGDIR/additional-classes are added. Subsequently, all classes in the file with the hostname are added. Finally classes defined by the variable ADDCLASSES are used. This variable must be a comma separated list of classes. You can define this variable on the kernel command line.</p>
<p>Finally, the class with the hostname and LAST are defined.</p>
<p>It's important that each line in a file containing a class name ends with a newline. If the newline is missing on the last line of a file, this class can't be added.</p>
<p>The exit code of every script is written to the file status.log in LOGDIR.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b></dt> 
<dd>Create debugging output.</dd> 
<dt><b>-h</b></dt> 
<dd>Show help, version and summary of options.</dd> 
<dt><b>-T</b></dt> 
<dd>Test if classes in CLASSFILE are defined multiple times. This should never happen. The test is executed after the classes are defined.</dd> 
<dt><b>-t tmpdir</b></dt> 
<dd>The file additional-classes is read from the directory tmpdir. Default value is /tmp/fai/.</dd> 
<dt><b>-v</b></dt> 
<dd>Create verbose output.   </dd>
</dl> <h2>EXAMPLES</h2>
<p>In FAI, fai-class is used in the following way:</p>
<p> <br/> # fai-class /fai/class /tmp/fai/FAI_CLASSES</p>
<p>Then the list of all classes is assigned to the variable classes.</p>
<p> <br/> classes=`cat /tmp/fai/FAI_CLASSES`</p>
 <h2>EXAMPLES FOR SCRIPTS</h2>

<pre>This is the script 01alias:
#! /bin/sh
catnc() { # cat but no comment lines
    grep -v &quot;^#&quot; $1
}
# echo architecture in upper case
dpkg --print-architecture | tr /a-z/ /A-Z/
uname -s | tr /a-z/ /A-Z/
# all hosts named ant?? use the classes in file anthill
case $HOSTNAME in
    ant??) catnc anthill ;;
esac
# a Beowulf cluster; all nodes except the master node
# use classes from file class/atoms
case $HOSTNAME in
    atom00) echo BEOWULF_MASTER ;;
    atom??) catnc atoms ;;
esac
# if host belongs to class C subnet 123.45.6.0 use class NET_6
case $IPADDR in
    123.45.6.*) echo NET_6 ;;
esac
Another EXAMPLE:
The script 24nis:
#! /bin/sh
# add NIS and the NIS domain name if YPDOMAIN is defined
if [ -n &quot;$YPDOMAIN&quot; ];then
   echo &quot;NIS $YPDOMAIN&quot; | tr /.a-z-/ /_A-Z_/
else
   echo NONIS
fi

</pre>
<p>You can define classes on the kernel command line by appening this to the kernel:</p>
<p> <br/> ADDCLASSES=CLASS1,CLASSX,CLASS3</p>
 <h2>NOTES</h2>
<p>All class names should be written in uppercase letters (except the class of the hostname). Do not use a dash, use an underscore. Only executable scripts in DIRECTORY are used. CLASSFILE is removed before writing to it. Scripts should not directly write to CLASSFILE. LOGDIR should not be writable for everybody.</p>
 <h2>SEE ALSO</h2>
<p>This program is part of FAI (Fully Automatic Installation). The FAI homepage is http://fai-project.org.</p>
 <h2>AUTHOR</h2>
<p>Written by Thomas Lange &lt;lange@cs.uni-koeln.de&gt;</p>
