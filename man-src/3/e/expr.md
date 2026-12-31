---

title: "expr(3)"
name: "expr"
section: "3"
letter: "e"
url: "/docs/linux/man/3-expr/"
description: "expr – c-like expression library"
---

<p>expr – c-like expression library</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;graphviz/expr.h&gt;
Expr_t*          exopen(Exdisc_t*);
Excc_t*          exccopen(Expr_t*, Exccdisc_t*);
int              exccclose(Excc_t*);
void             exclose(Expr_t*, int);
char*            excontext(Expr_t*, char*, int);
void             exerror(const char*, ...);
Extype_t         exeval(Expr_t*, Exnode_t*, void*);
Exnode_t*        exexpr(Expr_t*, const char*, Exid_t*, int);
Exnode_t*        excast(Expr_t*, Exnode_t*, int, Exnode_t*, int);
Exnode_t*        exnewnode(Expr_t*, int, int, int, Exnode_t*, Exnode_t*);
void             exfreenode(Expr_t*, Exnode_t*);
int              expush(Expr_t*, const char*, int, const char*, FILE*);
int              expop(Expr_t*);
int              excomp(Expr_t*, const char*, int, const char*, FILE*);
int              extoken(Expr_t*);
char*            extype(long int);
Extype_t         exzero(long int);</code></pre><h2>DESCRIPTION</h2>
<p>exopen() is the first function called. exclose() is the last function called. exccopen() is the called if code generation will be used. exccclose() releases the state information allocated in exccopen().</p>
