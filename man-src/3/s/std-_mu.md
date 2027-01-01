---
title: "std::_Mu(3)"
name: "std-_mu"
section: "3"
letter: "s"
url: "/docs/linux/man/3-std-_mu/"
description: "std::_Mu< _Arg, _IsBindExp, _IsPlaceholder >"
---

<p>std::_Mu&lt; _Arg, _IsBindExp, _IsPlaceholder &gt;</p>  <h2>Detailed Description</h2> <h3>template&lt;typename _Arg, bool _IsBindExp = is_bind_expression&lt;_Arg&gt;::value, bool _IsPlaceholder = (is_placeholder&lt;_Arg&gt;::value &gt; 0)&gt;</h3>
<p>class std::_Mu&lt; _Arg, _IsBindExp, _IsPlaceholder &gt;&quot;Maps an argument to bind() into an actual argument to the bound function object [func.bind.bind]/10. Only the first parameter should be specified: the rest are used to determine among the various implementations. Note that, although this class is a function object, it isn't entirely normal because it takes only two parameters regardless of the number of parameters passed to the bind expression. The first parameter is the bound argument and the second parameter is a tuple containing references to the rest of the arguments.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libstdc++ from the source code.</p>
