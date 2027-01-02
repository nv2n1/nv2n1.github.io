---
title: "mkc_check_decl(1)"
name: "mkc_check_decl"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mkc_check_decl/"
description: "mkc_check_decl – checks for define, variable, function, type, member or function prototype."
---

<p>mkc_check_decl – checks for define, variable, function, type, member or function prototype.</p> <h2>SYNOPSIS</h2>
<pre><code>mkc_check_decl [OPTIONS] &lt;check_type&gt; &lt;what&gt; [headers...]</code></pre><h2>DESCRIPTION</h2>
<p><i>check_type</i> is either <i> define</i>,<i> variable</i>,<i> func[0-9]</i>,<i> funcordefine[0-9]</i>,<i> type</i>,<i> member </i>or <i> prototype</i>. Depending on its value <b>mkc_check_decl</b> checks respectively for define, variable, function with the specified number of arguments (or equivalent define in case of funcordefine[0-9]), data type, member of structure or a function prototype in the specified <i>headers</i> by compiling a test program. <i>headers</i> is either a single header file or a list of headers, separated by comma. As a result <b>mkc_check_decl</b> prints either 1 (success) or 0 (failure) to stdout. By default, temporary and cache files _mkc_<i>&lt;check_type&gt;</i>_<i>&lt;what&gt;</i>_<i>&lt;lheader_h&gt;</i>.{c,err,res} are created under <b>MKC_CACHEDIR</b> directory. Here, <i>lheader_h</i> is the last header from comma-separated list <i>headers</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b></dt> 
<dd>display help message</dd>
</dl> <h2>ENVIRONMENT</h2>
<dl> 
<dt><b>CC</b></dt> 
<dd>Compiler. By default <i>cc</i> is used.</dd> 
<dt><b>CPPFLAGS, CFLAGS</b></dt> 
<dd>Options passed to the compiler, for example -I for additional directories that contain header files.</dd> 
<dt><b>MKC_VERBOSE</b></dt> 
<dd>If set to 1, verbose messages are output to stderr.</dd> 
<dt><b>MKC_SHOW_CACHED</b></dt> 
<dd>If set to 1 and MKC_VERBOSE is set to 1, cached results are output to stderr.</dd> 
<dt><b>MKC_COMMON_HEADERS</b></dt> 
<dd>List of header files to add to .c test program.</dd> 
<dt><b>MKC_CACHEDIR</b></dt> 
<dd>Directory where temporary and cache files are created. If unset they are created in a current directory.</dd> 
<dt><b>MKC_NOCACHE</b></dt> 
<dd>All results are cached unless MKC_NOCACHE variable is set to 1.</dd> 
<dt><b>MKC_DELETE_TMPFILES</b></dt> 
<dd>If set to 1, temporary files are removed.</dd>
</dl> <h2>EXAMPLES</h2>
<pre>   mkc_check_decl define __GNUC__
   mkc_check_decl define RTLD_LAZY dlfcn.h
   mkc_check_decl define FTS_W sys/types.h,sys/stat.h,fts.h
   mkc_check_decl variable sys_errlist errno.h
   mkc_check_decl variable __malloc_hook malloc.h
   mkc_check_decl func3 poll poll.h
   mkc_check_decl func2 fgetln stdio.h
   mkc_check_decl type mbstate_t wchar.h
   mkc_check_decl type long-long
   mkc_check_decl member tm.tm_isdst time.h
   mkc_check_decl member ifreq.ifr_addr.sa_len net/if.h
   mkc_check_decl member struct-stat.st_mtimespec sys/stat.h
   mkc_check_decl prototype 'int connect(int,const struct sockaddr*,socklen_t)' sys/socket.h
   mkc_check_decl prototype 'int connect(int,struct sockaddr*,socklen_t)' sys/socket.h
</pre> <h2>C FILE CONTENT</h2>
<dl> 
<dt><b>define</b></dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
#if defined(WHAT)
int func(void)
{
   return 0;
}
#else
#error &quot;WHAT is not a define&quot;
#endif
    </pre> </dd> 
<dt><b>variable</b></dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
int func(void)
{
   return sizeof ((WHAT)) &amp;&amp; (&amp;WHAT != 0);
}
    </pre> </dd> 
<dt><b>func3</b> (example for function with 3 arguments)</dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
void func (void)
{
   if (WHAT) return;
   WHAT(0,0,0);
}
    </pre> </dd> 
<dt><b>funcordefine3</b> (example for function/define with 3 arguments)</dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
void func (void)
{
   WHAT(0,0,0);
}
    </pre> </dd> 
<dt><b>type</b></dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
int func(void)
{
   return sizeof (WHAT);
}
    </pre> </dd> 
<dt><b>member (example for struct stat.st_mtimespec)</b></dt> 
<dd> <pre>#include &lt;sys/stat.h&gt;
int func(void)
{
   struct_stat var;
   return sizeof (var.st_mtimespec);
}
    </pre> </dd> 
<dt><b>prototype</b> (example for void ttt(int,char**) function)</dt> 
<dd> <pre>#include &lt;header1.h&gt;
 ...
#include &lt;headerN.h&gt;
void func (void);
void func2 (void);
void func (void)
{
   if (ttt) return;
}
void ttt(int, char**);
void func2 (void)
{
   if (ttt) return;
}
    </pre> </dd>
</dl> <h2>AUTHOR</h2>
<p>Aleksey Cheusov &lt;vle@gmx.net&gt;</p>
