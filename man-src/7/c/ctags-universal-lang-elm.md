---
title: "ctags-universal-lang-elm(7)"
name: "ctags-universal-lang-elm"
section: "7"
letter: "c"
url: "/docs/linux/man/7-ctags-universal-lang-elm/"
description: "ctags-lang-elm – Random notes about tagging Elm source code with Universal Ctags"
---

<p>ctags-lang-elm - Random notes about tagging Elm source code with Universal Ctags</p> <h2>SYNOPSIS</h2>
<pre><code>ctags ... --languages=+Elm ...
ctags ... --language-force=Elm ...
ctags ... --map-Elm=+.elm ...</code></pre><h2>DESCRIPTION</h2>
<p>The Elm parser is a PEG parser using PackCC, which is part of the ctags infrastructure. It should correctly process all top level statements, however there is a limitation with functions embedded in let/in blocks. They will mostly be fine, but sometimes a function in a let/in block will be omitted.</p> <h2>EXAMPLES</h2> <h3>Imports</h3>
<p>Imported modules are tagged, and their role is &quot;imported&quot;, not &quot;def&quot;. Types, functions, etc which are exposed via imported module have their role as &quot;exposed&quot;.</p>
<p>Exposed items are marked as being in the scope of their own module, not the module that's doing the importing.</p>
<p>&quot;input.elm&quot;</p> 
<pre>module SomeMod exposing (..)
import MyMod exposing
  ( map
  , Maybe
  , Result(..)
  , MyList(Empty)
  )
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+r --fields=+r input.elm&quot;</p> 
<pre>SomeMod input.elm       /^module SomeMod exposing (..)$/;&quot;      m       roles:def
MyMod   input.elm       /^import MyMod exposing$/;&quot;     m       roles:imported
map     input.elm       /^  ( map$/;&quot;   f       module:MyMod    roles:exposed
Maybe   input.elm       /^  , Maybe$/;&quot; t       module:MyMod    roles:exposed
Result  input.elm       /^  , Result(..)$/;&quot;    t       module:MyMod    roles:exposed
MyList  input.elm       /^  , MyList(Empty)$/;&quot; t       module:MyMod    roles:exposed
Empty   input.elm       /^  , MyList(Empty)$/;&quot; c       type:MyMod.MyList       roles:exposed
</pre>
<h3>Namespaces</h3>
<p>Namespaces are tagged and their role is &quot;def&quot;.</p>
<p>&quot;input.elm&quot;</p> 
<pre>module AMod exposing (..)
import MyImport as NSpace exposing (impFunc)
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+r --fields=+r input.elm&quot;</p> 
<pre>AMod    input.elm       /^module AMod exposing (..)$/;&quot; m       roles:def
NSpace  input.elm       /^import MyImport as NSpace exposing (impFunc)$/;&quot;      n       module:AMod     roles:def       moduleName:MyImport
MyImport        input.elm       /^import MyImport as NSpace exposing (impFunc)$/;&quot;      m       roles:imported
impFunc input.elm       /^import MyImport as NSpace exposing (impFunc)$/;&quot;      f       module:MyImport roles:exposed
</pre>
<h3>Type names</h3>
<p>Constructors top level functions will have type names.</p>
<p>&quot;input.elm&quot;</p> 
<pre>funcA : Int -&gt; Int
funcA a = a + 1
type B
    = B1Cons
      { x : Float
      , y : Float
      }
    | B2Cons String Integer
    | B3Cons
</pre>
<p>&quot;output.tags&quot; with &quot;--options=NONE -o - --sort=no --extras=+r --fields=+r input.elm&quot;</p> 
<pre>funcA   input.elm       /^funcA a = a + 1$/;&quot;   f       typeref:typename:Int -&gt; Int     roles:def
B       input.elm       /^type B$/;&quot;    t       roles:def
B1Cons  input.elm       /^    = B1Cons$/;&quot;      c       type:B  typeref:typename:{ x : Float , y : Float } -&gt; B roles:def
B2Cons  input.elm       /^    | B2Cons String Integer$/;&quot;       c       type:B  typeref:typename:String -&gt; Integer -&gt; B roles:def
B3Cons  input.elm       /^    | B3Cons$/;&quot;      c       type:B  typeref:typename:B      roles:def
</pre>
<h3>Function parameter lists</h3>
<p>Function parameter lists can be extracted into the tags file signature field. They are not really function signatures, but it's the closest concept available in ctags. Use &quot;--fields=+S&quot;.</p> 
<pre>funcA a1 a2 =
    a1 + a2
</pre>
<p>&quot;output.tags&quot; with &quot;--sort=no --extras=+r --fields=+rS&quot;</p> 
<pre>funcA       input.elm       /^funcA a1 a2 =$/;&quot;     f       signature:a1 a2 roles:def
</pre>
<h2>KNOWN LIMITATIONS</h2>
<p>The ctags signature field is used for function parameter lists, even though it's not an idea field. See above.</p>
<p>Elm requires all statements at the same logical level to have the same indentation. If there is additional indentation that line is part of the previous one. Therefore without over-complicating the PEG parser we have the following limitations...</p>
<p>Sometimes functions in let/in blocks will be omitted.</p>
<p>Functions in let/in blocks will be marked as being in the scope of their outer function, regardless of how deeply nested the let/in block is.</p>
<p>Functions in let/in blocks won't have type names.</p> <h2>SEE ALSO</h2>
<p>ctags(1), ctags-client-tools(7)</p>
