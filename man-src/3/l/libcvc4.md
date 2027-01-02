---
title: "libcvc4(3)"
name: "libcvc4"
section: "3"
letter: "l"
url: "/docs/linux/man/3-libcvc4/"
description: "libcvc4 – a library interface for the CVC4 theorem prover"
---

<p>libcvc4 – a library interface for the CVC4 theorem prover</p> <h2>SYNOPSIS</h2>
<p>A small program like:</p><pre><code>#include &lt;iostream&gt;
#include "expr/expr_manager.h"
#include "smt/smt_engine.h"
using namespace CVC4;
int main() {
  ExprManager em;
  SmtEngine smt(&amp;em);
  Expr onePlusTwo = em.mkExpr(kind::PLUS,
                              em.mkConst(Rational(1)),
                              em.mkConst(Rational(2)));
  std::cout &lt;&lt; language::SetLanguage(language::output::LANG_CVC4)
            &lt;&lt; smt.getInfo("name")
            &lt;&lt; " says that 1 + 2 = "
            &lt;&lt; smt.simplify(onePlusTwo)
            &lt;&lt; std::endl;
  return 0;
}</code></pre><p>gives the output:</p><p>"cvc4" says that 1 + 2 = 3</p><h2>DESCRIPTION</h2>
<p>The main classes of interest in CVC4's API are <i>ExprManager,</i> <i>SmtEngine,</i> and a few related ones like <i>Expr</i> and <i>Type.</i></p>
<p>The <i>ExprManager</i> is used to build up expressions and types, and the <i>SmtEngine</i> is used primarily to make assertions, check satisfiability/validity, and extract models and proofs.</p>
 <h2>SEE ALSO</h2>
<p><b>cvc4</b>(1), <b>libcvc4parser</b>(3)</p>
<p>Additionally, the CVC4 wiki contains useful information about the design and internals of CVC4. It is maintained at <b>http://cvc4.cs.stanford.edu/wiki/</b>.</p>
