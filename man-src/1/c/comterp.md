---
title: "comterp(1)"
name: "comterp"
section: "1"
letter: "c"
url: "/docs/linux/man/1-comterp/"
description: "comterp – distributed command interpreter demonstrator"
---

<p>comterp – distributed command interpreter demonstrator</p> <h2>SYNOPSIS</h2>
<pre><code>comterp
comterp remote
comterp server "portnum"
comterp logger "portnum"
comterp client "host" "portnum" ["file"]
comterp telcat "host" "portnum" ["file"]
comterp run "file"
comterp "expr"</code></pre><h2>DESCRIPTION</h2>
<p>comterp demonstrates the command interpreter incorporated into ivtools. A user (or client program) can interact with comterp via stdin and stdout or telnet (when ACE is built in). The command syntax is a semi-colon separated list of commands with arbitrary number of parameters enclosed in parenthesis, with support for optional parameters and keyword arguments, i.e:</p>
<p> <br/> command2(arg1 arg2 arg3 :key1 val1 :key2 val2); <br/> command1(arg1 arg2 arg3 :key1 val1 :key2 val2)</p>
<p>C-like binary expressions can be embedded anywhere in the command language, using the operators in the table below. Variables can be created on the fly with an assignment operator (i.e &quot;ball=1&quot; creates a integer &quot;ball&quot; variable set to 1). Unterminated expressions cause an automatic command line extension (until the parser determines the expression is complete). &quot;(), &quot;{}&quot;, and &quot;[]&quot; can all be used interchangeably.</p>
 <h2>COMMAND OPTIONS</h2>
<p>comterp</p>
<p>Invoke a single command interpreter to interact with via stdin and stdout.</p>
<p>comterp remote</p>
<p>Invoke a single command interpreter, like the default, and include a remote command for accessing other comterp's in server mode.</p>
<p>comterp server &quot;portnum&quot;</p>
<p>Listens for and accept connections on portnum, then setup a command interpreter to wait for and process commands from that connection.</p>
<p>comterp logger &quot;portnum&quot;</p>
<p>Listens for and accept connections on portnum, then simply forward the incoming messages to stdout, while ack'ing back with newlines. For debugging purposes, not really a use of the interpreter.</p>
<p>comterp client &quot;host&quot; &quot;portnum&quot; [&quot;file&quot;]</p>
<p>Connect to a portnum on a host and send/receive new-line terminated text buffers. For debugging purposes, not really a use of the interpreter.</p>
<p>comterp telcat &quot;host&quot; &quot;portnum&quot; [&quot;file&quot;]</p>
<p>Connect to a portnum on a host, cat the file, then close the connection. Not really a use of the interpreter either.</p>
<p>comterp run &quot;file&quot;</p>
<p>Run contents of file then exit.</p>
<p>comterp &quot;expr&quot;</p>
<p>Evaluate single expression then exit.</p>
 <h2>OPERATOR TABLE</h2>
<pre>    Operators  Command Name   Priority    Order       Type
    ---------  ------------   --------    -----       ----
    .          dot            130         R-to-L      binary
    `          bquote         125         R-to-L      unary-prefix
    !          negate         110         R-to-L      unary-prefix
    ~          bit_not        110         R-to-L      unary-prefix
    ++         incr           110         R-to-L      unary-prefix
    ++         incr_after     110         R-to-L      unary-postfix
    -          minus          110         R-to-L      unary-prefix
    --         decr           110         R-to-L      unary-prefix
    --         decr_after     110         R-to-L      unary-postfix
    **         repeat         90          L-to-R      binary
    ..         iterate        80          L-to-R      binary
    %          mod            70          L-to-R      binary
    *          mpy            70          L-to-R      binary
    /          div            70          L-to-R      binary
    +          add            60          L-to-R      binary
    -          sub            60          L-to-R      binary
    &lt;&lt;         lshift         55          L-to-R      binary
    &gt;&gt;         rshift         55          L-to-R      binary
    &lt;          lt             50          L-to-R      binary
    &lt;=         lt_or_eq       50          L-to-R      binary
    &gt;          gt             50          L-to-R      binary
    &gt;=         gt_or_eq       50          L-to-R      binary
    !=         not_eq         45          L-to-R      binary
    ==         eq             45          L-to-R      binary
    &amp;          bit_and        44          L-to-R      binary
    ^          bit_xor        43          L-to-R      binary
    |          bit_or         42          L-to-R      binary
    &amp;&amp;         and            41          L-to-R      binary
    ||         or             40          L-to-R      binary
    ,          tuple          35          L-to-R      binary
    ,,         stream concat  33          L-to-R      binary
    $          stream         32          R-to-L      unary-prefix
    $$         list           32          R-to-L      unary-prefix
    %=         mod_assign     30          R-to-L      binary
    *=         mpy_assign     30          R-to-L      binary
    +=         add_assign     30          R-to-L      binary
    -=         sub_assign     30          R-to-L      binary
    /=         div_assign     30          R-to-L      binary
    =          assign         30          R-to-L      binary
    ;          seq            10          L-to-R      binary</pre>
 <h2>MATHEMATICAL COMMANDS:</h2><p> n=min(a b) -- return minimum of a and b</p>
<p> <br/> n=max(a b) -- return maximum of a and b</p>
<p> <br/> n=abs(a) -- return absolute value of a</p>
<p> <br/> dbl=exp(x) -- returns the value e raised to the power of x</p>
<p> <br/> dbl=log(x) -- returns the natural logarithm of x</p>
<p> <br/> dbl=log10(x) -- returns the base-10 logarithm of x</p>
<p> <br/> dbl=log2(x) -- returns the base-2 logarithm of x</p>
<p> <br/> dbl=pow(x y) -- returns the value of x raised to the power of y</p>
<p> <br/> dbl=acos(x) -- returns the arc cosine of x in radians</p>
<p> <br/> dbl=asin(x) -- returns the arc sine of x in radians</p>
<p> <br/> dbl=atan(x) -- returns the arc tangent of x in radians</p>
<p> <br/> dbl=atan2(y x) -- returns the arc tangent of y over x</p>
<p> <br/> dbl=cos(x) -- returns the cosine of x radians</p>
<p> <br/> dbl=sin(x) -- returns the sine of x radians</p>
<p> <br/> dbl=tan(x) -- returns the tangent of x radians</p>
<p> <br/> dbl=sqrt(x) -- returns square root of x</p>
<p> <br/> dbl=pi() -- returns the value of pi</p>
<p> <br/> dbl=radtodeg(dbl) -- convert radians to degrees</p>
<p> <br/> dbl=degtorad(dbl) -- convert degrees to radians</p>
<p> <br/> num=floor(num) -- return closest integer value less than or equal to argument</p>
<p> <br/> num=ceil(num) -- return closest integer value greater than or equal to argument</p>
<p> <br/> num=round(num) -- return closest integer value</p>
 <h2>AFFINE TRANSFORM AND MATRIX COMMANDS:</h2><p> point=xform(x,y a00,a01,a10,a11,a20,a21) -- affine transform of x,y coordinates</p>
<p> <br/> affine=invert(a00,a01,a10,a11,a20,a21) -- invert affine transform</p>
<p> <br/> matrix=xpose(matrix) -- transpose an arbitrary matrix</p>
<p> <br/> matrix=matrix*matrix -- matrix multiplication</p>
 <h2>STATISTICAL/RANDOM COMMANDS:</h2><p> sum(val1[,val2[,...,valn]]) -- return sum of values</p>
<p> <br/> mean(val1[,val2[,...,valn]]) -- return mean of values</p>
<p> <br/> var(val1[,val2[,...,valn]]) -- return variance of values</p>
<p> <br/> stddev(val1[,val2[,...,valn]]) -- return standard deviation of values</p>
<p> <br/> rand([minval,maxval]) -- return random number between 0 and 1 or minval,maxval</p>
<p> <br/> srand(seedval) -- seed random number generator</p>
 <h2>LIST COMMANDS:</h2><p> lst=list([lst|strm|val|fileobj|pipeobj) :strmlst :attr :size n) -- create list, copy list, or convert stream</p>
<p> <br/> val=at(lst|attrlst|str n :set val :ins val) -- return (or set or insert after) nth item in a list or string</p>
<p> <br/> num=size(lst|attrlst|str) -- return size of a list (or string)</p>
<p> <br/> val=index(lst|str val|char|str :last :all :substr) -- return index of value (or char or string) in list (or string), nil if not found.</p>
 <h2>STREAM COMMANDS:</h2><p> strm=stream(strm|lst|attrlst|val|fileobj|pipeobj) -- copy stream or convert list (unary $)</p>
<p> <br/> val=next(stream :skim) -- return next value from stream, don't recurse if :skim</p>
<p> <br/> cnt=each(strm) -- traverse stream returning its length</p>
<p> <br/> comp=filter(comps classid) -- filter stream of comps for matching classid</p>
 <h2>CONTROL COMMANDS (using post evaluation):</h2><p> val=cond(testexpr trueexpr falseexpr) -- evaluate testexpr, and if true, evaluate and return trueexpr, otherwise evaluate and return falseexpr</p>
<p> <br/> val=if(testexpr :then expr :else expr) -- evaluate testexpr and execute the :then expression if true, the :else expression if false.</p>
<p> <br/> val=for(initexpr whileexpr [nextexpr [bodyexpr]] :body expr) -- for loop</p>
<p> <br/> val=while([testexpr [bodyexpr]] :nilchk :until :body expr ) -- while loop</p>
<p> <br/> val=switch(val key-body-pairs) -- switch statement (:casen for pos., :case_n for neg., otherwise :symbol)</p>
<p> <br/> continue -- skip to next iteration of for or while loop</p>
<p> <br/> break([retval]) -- break out of for or while loop</p>
 <h2>SYMBOL COMMANDS</h2><p> val=global(sym)|global(sym)=val|global(sym :clear)|global(:cnt) -- make symbol global</p>
<p> <br/> int|lst=symid([sym [sym ...]] :max :cnt) -- return integer id(s) associated with symbol(s)</p>
<p> <br/> sym|lst=symbol(symid [symid ...]) -- return symbol(s) associated with integer id(s)</p>
<p> <br/> val|lst=symval(symv [symv ...]) -- return value(s) associated with symbol variables(s)</p>
<p> <br/> symv|lst=symadd(sym|str [sym|str ...]) -- create symbol(s) and return without lookup.</p>
<p> <br/> sym=symvar(symv) -- return symbol of symbol variable without lookup, for use on left hand side of assignment</p>
<p> <br/> str=symstr(symv) -- return string version of symbol in symbol variable</p>
<p> <br/> sym=bquote(sym) -- LISP-like backquote operator, returns symbol without lookup</p>
<p> <br/> n=strref(str|symid) -- return string reference count</p>
<p> <br/> bool=eq(sym1 sym2 :sym) -- symbol comparison</p>
 <h2>FILE COMMANDS</h2><p> fileobj|pipeobj=open([filename [modestr]] :pipe :in :out :err) -- open file command</p>
<p> <br/> close(fileobj|pipeobj|sockobj) -- close file command</p>
<p> <br/> [str]=print([fmtstr] [val [val1 [... valn]]] :string|:str :out :err :file fileobj|pipeobj :prefix str :flush) -- print value with optional format string</p>
<p> <br/> str=gets(fileobj|pipeobj|sockobj) -- gets a new-line terminated string from a file</p>
 <h2>STRING COMMANDS</h2><p> lst=split(sym|str :tokstr [delim] :tokval [delim] :keep :reverse) -- split symbol or string into list of characters (or tokens).</p>
<p> <br/> str=join(lst :sym) -- join list of characters into string</p>
<p> <br/> str=substr(str n|str :after :nonil) -- extract characters from a string (:nonil returns string if no match)</p>
<p> <br/> bool=eq(str1 str2 :n len) -- partial string comparison</p>
 <h2>ATTRIBUTE COMMANDS</h2><p> sym=attrname(attribute) -- return name field of dotted pair</p>
<p> <br/> val=attrval(attribute) -- return value field of dotted pair</p>
<p> <br/> dotlst=dot(name) -- construct empty dotted pair list</p>
 <h2>INFO COMMANDS</h2><p> help(cmdname [cmdname ...] :all :posteval) -- help for commands</p>
<p> <br/> optable(:bypri :byopr :bycom) -- print contents of operator table</p>
 <h2>DEBUG COMMANDS</h2><p> val=trace([flag] :get) -- toggle or set trace mode</p>
<p> <br/> pause([msgstr]) -- pause script execution until C/R</p>
<p> <br/> step() -- toggle stepwise script execution</p>
<p> <br/> mute([flag]) -- set or toggle mute flag</p>
<p> <br/> postfix(arg1 [arg2 [arg3 ... [argn]]]) -- echo unevaluated postfix arguments (with [narg|nkey] after defined commands, {narg|nkey} after undefined commands, (narg) after keys, and a * following post-evaluation commands)</p>
<p> <br/> parse(fileobj) -- parse a single expression from a file</p>
 <h2>CONTROL COMMANDS</h2><p> arr=posteval(arg1 [arg2 [arg3 ... [argn]]]) -- post-evaluate every fixed argument (until nil) and return array 				 <br/> quit() -- quit the interpreter</p>
<p> <br/> exit() -- exit entire application</p>
<p> <br/> empty() -- empty statement</p>
<p> <br/> val=run(filename :str :popen) -- run commands from file (or string)</p>
<p> <br/> sockobj=%s(hoststr portnum ) -- create and open socket object</p>
<p> <br/> val=remote(hoststr|sockobj [portnum] cmdstr :nowait :str) -- remotely evaluate command string then locally evaluate result string</p>
<p> <br/> val=eval(cmdstr|funcobj [cmdstr|funcobj ...] :symret ) -- evaluate string (or funcobj) as commands, optionally return symbol instead of nil</p>
<p> <br/> funcobj=func(body :echo) -- encapsulate a body of commands into an executable object</p>
<p> <br/> val=shell(cmdstr) -- evaluate command in shell</p>
<p> <br/> usleep(msec) -- sleep microseconds</p>
 <h2>UTILITY COMMANDS</h2><p> nil([...]) -- accept any arguments and return nil</p>
<p> <br/> true([...]) -- accept any arguments and return true</p>
<p> <br/> false([...]) -- accept any arguments and return false</p>
<p> <br/> c=char(num :u) -- convert any numeric to a char</p>
<p> <br/> s=short(num :u) -- convert any numeric to a short</p>
<p> <br/> i=int(num :u) -- convert any numeric to an int</p>
<p> <br/> l=long(num :u) -- convert any numeric to a long</p>
<p> <br/> f=float(num) -- convert any numeric to a float</p>
<p> <br/> d=double(num) -- convert any numeric to a double</p>
<p> <br/> sym|lst=type(val [val ...]) -- return type symbol(s) for value(s)</p>
<p> <br/> sym|lst=class(val [val ...]) -- return class symbol(s) for value(s) of object type</p>
<p> <br/> int=ctoi(char) -- convert character to integer</p>
<p> <br/> flag=isspace(char) -- return true if character is whitespace</p>
<p> <br/> flag=isdigit(char) -- return true if character is a numeric digit</p>
<p> <br/> flag=isspace(char) -- return true if character is alphabetical</p>
<p> <br/> str=arg(n) -- return command line argument</p>
<p> <br/> n=narg(n) -- return number of command line arguments</p>
<p> <br/> num=nand(a b) -- bitwise NAND(negated AND)</p>
<p> <br/> num=nor(a b) -- bitwise NOR (negated OR)</p>
<p> <br/> num=xnor(a b) -- bitwise XNOR (negated XOR)</p>
<p> <br/> dateobj|int = date([num|str|dateobj] :day :month :year :daymo :weekday) -- create date from days since 1/1/1901 or string</p>

 <h2>ONLY IN SERVER MODE</h2><p> str=timeexpr(comstr :sec n) -- command string to execute at intervals</p>
 <h2>SEE ALSO</h2>
<p>	comdraw</p>
 <h2>WEB PAGES</h2>
<p>	 http://www.ivtools.org/ivtools/comterp.html</p>
