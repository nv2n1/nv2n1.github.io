---
title: "fenicsformcompilerx(1)"
name: "fenicsformcompilerx"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fenicsformcompilerx/"
description: "fenicsformcompilerx – FFCx Documentation"
---

<p>fenicsformcompilerx – FFCx Documentation</p>
<p>The is a new version of the FEniCS Form Compiler. It is developed at &lt;https://github.com/FEniCS/ffcx&gt;.</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx</b></td> <td>FEniCS Form Compiler (FFCx).</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.__main__</b></td> <td>Run FFCx on a UFL file.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.analysis</b></td> <td>Compiler stage 1: Analysis.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.compiler</b></td> <td>Main interface for compilation of forms.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.element_interface</b></td> <td>Finite element interface.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.formatting</b></td> <td>Compiler stage 5: Code formatting.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.main</b></td> <td>Command-line interface to FFCx.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.naming</b></td> <td>Naming.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.codegeneration</b></td> <td>FFCx code generation.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.options</b></td> <td>Options.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ffcx.ir.representation</b></td> <td>Compiler stage 2: Code representation.</td> </tr> <tr> <td style="border-right-style: solid;"><b>ffcx.ir.representationutils</b></td> <td>Utility functions for some code shared between representations.</td> </tr>
</table> <h2>FFCX</h2>
<p>FEniCS Form Compiler (FFCx).</p>
<p>FFCx compiles finite element variational forms into C code.</p> <h2>FFCX.__MAIN__</h2>
<p>Run FFCx on a UFL file.</p> <h2>FFCX.ANALYSIS</h2>
<p>Compiler stage 1: Analysis.</p>
<p>This module implements the analysis/preprocessing of variational forms, including automatic selection of elements, degrees and form representation type.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>analyze_ufl_objects</b>(ufl_objects, scalar_type)</td> <td>Analyze ufl object(s).</td> </tr>
</table>
<p>Classes</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>UFLData</b>(form_data, unique_elements, ...)</td> <td>UFL data.</td> </tr>
</table> <dl> 
<dt><b>class ffcx.analysis.UFLData(form_data: tuple[FormData, ...], unique_elements: list[basix.ufl._ElementBase], element_numbers: dict[basix.ufl._ElementBase, int], unique_coordinate_elements: list[basix.ufl._ElementBase], expressions: list[tuple[ufl.core.expr.Expr, npt.NDArray[np.floating], ufl.core.expr.Expr]])</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>UFL data.</p> <p>Create new instance of UFLData(form_data, unique_elements, element_numbers, unique_coordinate_elements, expressions)</p> </dd>
</dl> <dl> 
<dt><b>element_numbers: dict[basix.ufl._ElementBase, int]</b></dt> 
<dd>Mapping to unique numbers for all elements</dd>
</dl>

<dl> 
<dt><b>expressions: list[tuple[ufl.core.expr.Expr, npt.NDArray[np.floating], ufl.core.expr.Expr]]</b></dt> 
<dd>List of all expressions after post-processing, with evaluation points and original expression</dd>
</dl>

<dl> 
<dt><b>form_data: tuple[FormData, ...]</b></dt> 
<dd>FormData objects</dd>
</dl>

<dl> 
<dt><b>unique_coordinate_elements: list[basix.ufl._ElementBase]</b></dt> 
<dd>Unique coordinate elements across all forms and expressions</dd>
</dl>

<dl> 
<dt><b>unique_elements: list[basix.ufl._ElementBase]</b></dt> 
<dd>Unique elements across all forms and expressions</dd>
</dl>
<dl> 
<dt><b>ffcx.analysis.analyze_ufl_objects(ufl_objects: list[Form | _ElementBase | Mesh | tuple[Expr, ndarray[tuple[Any, ...], dtype[floating]]]], scalar_type: DTypeLike) -&gt; UFLData</b></dt> 
<dd>Analyze ufl object(s).</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ufl_objects</b> -- UFL objects</li> <li><b>scalar_type</b> -- Scalar type that should be used for the analysis</li>
</ul>
<dl> 
<dt><b>Returns</b></dt> 
<dd>A named tuple <b>UFLData</b>.</dd>
</dl>
<h2>FFCX.COMPILER</h2>
<p>Main interface for compilation of forms.</p>
<p>Breaks the compilation into several sequential stages. The output of each stage is the input of the next stage.</p> <h3>Compiler stages</h3> <dl> 
<dt>0.</dt> 
<dd>Language, parsing</dd>
</dl> <ul> <li>Input: Python code or .ufl file</li> <li>Output: UFL form</li>
</ul>
<p>This stage consists of parsing and expressing a form in the UFL form language. This stage is handled by UFL.</p>
<dl> 
<dt>1.</dt> 
<dd>Analysis</dd>
</dl> <ul> <li>Input: UFL form</li> <li>Output: Preprocessed UFL form and FormData (metadata)</li>
</ul>
<p>This stage preprocesses the UFL form and extracts form metadata. It may also perform simplifications on the form.</p>
<dl> 
<dt>2.</dt> 
<dd>Code representation</dd>
</dl> <ul> <li>Input: Preprocessed UFL form and FormData (metadata)</li> <li>Output: Intermediate Representation (IR)</li>
</ul>
<p>This stage examines the input and generates all data needed for code generation. This includes generation of finite element basis functions, extraction of data for mapping of degrees of freedom and possible precomputation of integrals. Most of the complexity of compilation is handled in this stage.</p>
<p>The IR is stored as a dictionary, mapping names of UFCx functions to data needed for generation of the corresponding code.</p>
<dl> 
<dt>3.</dt> 
<dd>Code generation</dd>
</dl> <ul> <li>Input: Intermediate Representation (IR)</li> <li>Output: C code</li>
</ul>
<p>This stage examines the IR and generates the actual C code for the body of each UFCx function.</p>
<p>The code is stored as a dictionary, mapping names of UFCx functions to strings containing the C code of the body of each function.</p>
<dl> 
<dt>4.</dt> 
<dd>Code formatting</dd>
</dl> <ul> <li>Input: C code</li> <li>Output: C code files</li>
</ul>
<p>This stage examines the generated C++ code and formats it according to the UFCx format, generating as output one or more .h/.c files conforming to the UFCx format.</p><p>Functions</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>compile_ufl_objects</b>(ufl_objects, options[, ...])</td> <td>Generate UFCx code for a given UFL objects.</td> </tr>
</table> <dl> 
<dt><b>ffcx.compiler.compile_ufl_objects(ufl_objects: list[Any], options: dict[str, int | float | DTypeLike], object_names: dict[int, str] | None = None, namespace: str | None = None, visualise: bool = False) -&gt; tuple[list[str], tuple[str, ...]]</b></dt> 
<dd>Generate UFCx code for a given UFL objects.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 

</dl> <ul> <li><b>ufl_objects</b> -- Objects to be compiled. Accepts elements, forms, integrals or coordinate mappings.</li> <li><b>object_names</b> -- Map from object Python id to object name</li> <li><b>namespace</b> -- Convenience namespace/prefix for generated code.</li> <li><b>options</b> -- Options</li> <li><b>visualise</b> -- <p>Toggle visualisation</p> <p>Returns: tuple containing list of code file strings and tuple of associated file suffixes.</p>  </li>
</ul>
<h2>FFCX.ELEMENT_INTERFACE</h2>
<p>Finite element interface.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>basix_index</b>(indices)</td> <td>Get the Basix index of a derivative.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>create_quadrature</b>(cellname, degree, rule, ...)</td> <td>Create a quadrature rule.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>map_edge_points</b>(points, edge, cellname)</td> <td>Map points from a reference edge to a physical edge.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>map_facet_points</b>(points, facet, cellname)</td> <td>Map points from a reference facet to a physical facet.</td> </tr> <tr> <td style="border-right-style: solid;"><b>reference_cell_vertices</b>(cellname)</td> <td>Get the vertices of a reference cell.</td> </tr>
</table> <dl> 
<dt><b>ffcx.element_interface.basix_index(indices: tuple[int]) -&gt; int</b></dt> 
<dd>Get the Basix index of a derivative.</dd>
</dl><dl> 
<dt><b>ffcx.element_interface.create_quadrature(cellname: str, degree: int, rule: str, elements: list[_ElementBase]) -&gt; tuple[ArrayLike, ArrayLike]</b></dt> 
<dd>Create a quadrature rule.</dd>
</dl><dl> 
<dt><b>ffcx.element_interface.map_edge_points(points: ndarray[tuple[Any, ...], dtype[float64]], edge: int, cellname: str) -&gt; ndarray[tuple[Any, ...], dtype[float64]]</b></dt> 
<dd>Map points from a reference edge to a physical edge.</dd>
</dl><dl> 
<dt><b>ffcx.element_interface.map_facet_points(points: ndarray[tuple[Any, ...], dtype[float64]], facet: int, cellname: str) -&gt; ndarray[tuple[Any, ...], dtype[float64]]</b></dt> 
<dd>Map points from a reference facet to a physical facet.</dd>
</dl><dl> 
<dt><b>ffcx.element_interface.reference_cell_vertices(cellname: str) -&gt; ndarray[tuple[Any, ...], dtype[float64]]</b></dt> 
<dd>Get the vertices of a reference cell.</dd>
</dl><h2>FFCX.FORMATTING</h2>
<p>Compiler stage 5: Code formatting.</p>
<p>This module implements the formatting of UFCx code from a given dictionary of generated C++ code for the body of each UFCx function.</p>
<p>It relies on templates for UFCx code available as part of the module ufcx_utils.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>format_code</b>(code_blocks)</td> <td>Format given code in UFCx format.</td> </tr> <tr> <td style="border-right-style: solid;"><b>write_code</b>(code, prefix, suffixes, output_dir)</td> <td>Write code to files.</td> </tr>
</table> <dl> 
<dt><b>ffcx.formatting.format_code(code_blocks: CodeBlocks) -&gt; list[str]</b></dt> 
<dd>Format given code in UFCx format. <p>Returns two strings with header and source file contents.</p> </dd>
</dl><dl> 
<dt><b>ffcx.formatting.write_code(code: list[str], prefix: str, suffixes: tuple[str, ...], output_dir: str) -&gt; None</b></dt> 
<dd>Write code to files.</dd>
</dl><h2>FFCX.MAIN</h2>
<p>Command-line interface to FFCx.</p>
<p>Parse command-line arguments and generate code from input UFL form files.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>main</b>([args])</td> <td>Run ffcx on a UFL file.</td> </tr>
</table> <dl> 
<dt><b>ffcx.main.main(args: Sequence[str] | None = None) -&gt; int</b></dt> 
<dd>Run ffcx on a UFL file.</dd>
</dl><h2>FFCX.NAMING</h2>
<p>Naming.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>compute_signature</b>(ufl_objects, tag)</td> <td>Compute the signature hash.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>expression_name</b>(expression, prefix)</td> <td>Get expression name.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>form_name</b>(original_form, form_id, prefix)</td> <td>Get form name.</td> </tr> <tr> <td style="border-right-style: solid;"><b>integral_name</b>(original_form, integral_type, ...)</td> <td>Get integral name.</td> </tr>
</table> <dl> 
<dt><b>ffcx.naming.compute_signature(ufl_objects: list[Form] | list[tuple[Expr, ndarray[tuple[Any, ...], dtype[floating]]]], tag: str) -&gt; str</b></dt> 
<dd>Compute the signature hash. <p>Based on the UFL type of the objects and an additional optional 'tag'.</p> </dd>
</dl><dl> 
<dt><b>ffcx.naming.expression_name(expression: tuple[Expr, ndarray[tuple[Any, ...], dtype[floating]]], prefix: str) -&gt; str</b></dt> 
<dd>Get expression name.</dd>
</dl><dl> 
<dt><b>ffcx.naming.form_name(original_form: Form, form_id: int, prefix: str) -&gt; str</b></dt> 
<dd>Get form name.</dd>
</dl><dl> 
<dt><b>ffcx.naming.integral_name(original_form: Form, integral_type: str, form_id: int, subdomain_id: Literal['everywhere'] | Integral | tuple[Integral, ...], prefix: str) -&gt; str</b></dt> 
<dd>Get integral name.</dd>
</dl><h2>FFCX.CODEGENERATION</h2>
<p>FFCx code generation.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>get_include_path</b>()</td> <td>Return location of UFCx header files.</td> </tr> <tr> <td style="border-right-style: solid;"><b>get_signature</b>()</td> <td>Return SHA-1 hash of the contents of ufcx.h.</td> </tr>
</table> <dl> 
<dt><b>ffcx.codegeneration.get_include_path()</b></dt> 
<dd>Return location of UFCx header files.</dd>
</dl><dl> 
<dt><b>ffcx.codegeneration.get_signature()</b></dt> 
<dd>Return SHA-1 hash of the contents of ufcx.h. <p>In this implementation, the value is computed on import.</p> </dd>
</dl><h2>FFCX.OPTIONS</h2>
<p>Options.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>get_language</b>(options)</td> <td>Retrieve the language option from the options database.</td> </tr> <tr> <td style="border-right-style: solid;"><b>get_options</b>([priority_options])</td> <td>Return (a copy of) the merged option values for FFCX.</td> </tr>
</table> <dl> 
<dt><b>ffcx.options.get_language(options: dict[str, int | float | DTypeLike]) -&gt; str</b></dt> 
<dd>Retrieve the language option from the options database. <p>Applies for internal languages the alias conversion.</p> </dd>
</dl><dl> 
<dt><b>ffcx.options.get_options(priority_options: dict[str, DTypeLike | int | float] | None = None) -&gt; dict[str, int | float | DTypeLike]</b></dt> 
<dd>Return (a copy of) the merged option values for FFCX.</dd>
</dl> <dl> 
<dt><b>Parameters</b></dt> 
<dd><b>priority_options</b> -- take priority over all other option values (see notes)</dd> 
<dt><b>Returns</b></dt> 
<dd>merged option values</dd>
</dl>
<p><b>Note:</b></p> <p>This function sets the log level from the merged option values prior to returning.</p><p>The <i>ffcx_options.json</i> files are cached on the first call. Subsequent calls to this function use this cache.</p>
<p>Priority ordering of options from highest to lowest is:</p> <ul> <li><b>priority_options</b> (API and command line options)</li> <li><b>$PWD/ffcx_options.json</b> (local options)</li> <li><b>$XDG_CONFIG_HOME/ffcx/ffcx_options.json</b> (user options)</li> <li><b>FFCX_DEFAULT_OPTIONS</b> in <i>ffcx.options</i></li>
</ul>
<p><i>XDG_CONFIG_HOME</i> is <i>~/.config/</i> if the environment variable is not set.</p>
<p>Example <i>ffcx_options.json</i> file:</p> <p>{ &quot;epsilon&quot;: 1e-7 }</p><h2>FFCX.IR.REPRESENTATION</h2>
<p>Compiler stage 2: Code representation.</p>
<p>Module computes intermediate representations of forms. For each UFC function, we extract the data needed for code generation at a later stage.</p>
<p>The representation should conform strictly to the naming and order of functions in UFC. Thus, for code generation of the function &quot;foo&quot;, one should only need to use the data stored in the intermediate representation under the key &quot;foo&quot;.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>basix_cell_from_string</b>(string)</td> <td>Convert a string to a Basix CellType.</td> </tr> <tr> <td style="border-right-style: solid;"><b>compute_ir</b>(analysis, object_names, prefix, ...)</td> <td>Compute intermediate representation.</td> </tr>
</table>
<p>Classes</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>DataIR</b>(integrals, forms, expressions)</td> <td>Intermediate representation of data.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>ExpressionIR</b>(expression, ...)</td> <td>Intermediate representation of a DOLFINx Expression.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>FormIR</b>(id, name, signature, rank, ...)</td> <td>Intermediate representation of a form.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>IntegralIR</b>(expression, rank, ...)</td> <td>Intermediate representation of an integral.</td> </tr> <tr> <td style="border-right-style: solid;"><b>QuadratureIR</b>(cell_shape, points, weights)</td> <td>Intermediate representation of a quadrature rule.</td> </tr>
</table> <dl> 
<dt><b>class ffcx.ir.representation.DataIR(integrals: list[IntegralIR], forms: list[FormIR], expressions: list[ExpressionIR])</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Intermediate representation of data.</p> <p>Create new instance of DataIR(integrals, forms, expressions)</p> </dd>
</dl> <dl> 
<dt><b>expressions: list[ExpressionIR]</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>forms: list[FormIR]</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>integrals: list[IntegralIR]</b></dt> 
<dd>Alias for field number 0</dd>
</dl>
<dl> 
<dt><b>class ffcx.ir.representation.ExpressionIR(expression: CommonExpressionIR, original_coefficient_positions: list[int], coefficient_names: list[str], constant_names: list[str], name_from_uflfile: str)</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Intermediate representation of a DOLFINx Expression.</p> <p>Create new instance of ExpressionIR(expression, original_coefficient_positions, coefficient_names, constant_names, name_from_uflfile)</p> </dd>
</dl> <dl> 
<dt><b>coefficient_names: list[str]</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>constant_names: list[str]</b></dt> 
<dd>Alias for field number 3</dd>
</dl>

<dl> 
<dt><b>expression: CommonExpressionIR</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>name_from_uflfile: str</b></dt> 
<dd>Alias for field number 4</dd>
</dl>

<dl> 
<dt><b>original_coefficient_positions: list[int]</b></dt> 
<dd>Alias for field number 1</dd>
</dl>
<dl> 
<dt><b>class ffcx.ir.representation.FormIR(id: int, name: str, signature: str, rank: int, num_coefficients: int, name_from_uflfile: str, original_coefficient_positions: list[int], coefficient_names: list[str], num_constants: int, constant_ranks: list[int], constant_shapes: list[list[int]], constant_names: list[str], finite_element_hashes: list[int], integral_names: dict[str, list[str]], integral_domains: dict[str, list[basix.CellType]], subdomain_ids: dict[str, list[int]])</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Intermediate representation of a form.</p> <p>Create new instance of FormIR(id, name, signature, rank, num_coefficients, name_from_uflfile, original_coefficient_positions, coefficient_names, num_constants, constant_ranks, constant_shapes, constant_names, finite_element_hashes, integral_names, integral_domains, subdomain_ids)</p> </dd>
</dl> <dl> 
<dt><b>coefficient_names: list[str]</b></dt> 
<dd>Alias for field number 7</dd>
</dl>

<dl> 
<dt><b>constant_names: list[str]</b></dt> 
<dd>Alias for field number 11</dd>
</dl>

<dl> 
<dt><b>constant_ranks: list[int]</b></dt> 
<dd>Alias for field number 9</dd>
</dl>

<dl> 
<dt><b>constant_shapes: list[list[int]]</b></dt> 
<dd>Alias for field number 10</dd>
</dl>

<dl> 
<dt><b>finite_element_hashes: list[int]</b></dt> 
<dd>Alias for field number 12</dd>
</dl>

<dl> 
<dt><b>id: int</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>integral_domains: dict[str, list[CellType]]</b></dt> 
<dd>Alias for field number 14</dd>
</dl>

<dl> 
<dt><b>integral_names: dict[str, list[str]]</b></dt> 
<dd>Alias for field number 13</dd>
</dl>

<dl> 
<dt><b>name: str</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>name_from_uflfile: str</b></dt> 
<dd>Alias for field number 5</dd>
</dl>

<dl> 
<dt><b>num_coefficients: int</b></dt> 
<dd>Alias for field number 4</dd>
</dl>

<dl> 
<dt><b>num_constants: int</b></dt> 
<dd>Alias for field number 8</dd>
</dl>

<dl> 
<dt><b>original_coefficient_positions: list[int]</b></dt> 
<dd>Alias for field number 6</dd>
</dl>

<dl> 
<dt><b>rank: int</b></dt> 
<dd>Alias for field number 3</dd>
</dl>

<dl> 
<dt><b>signature: str</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>subdomain_ids: dict[str, list[int]]</b></dt> 
<dd>Alias for field number 15</dd>
</dl>
<dl> 
<dt><b>class ffcx.ir.representation.IntegralIR(expression: CommonExpressionIR, rank: int, enabled_coefficients: list[bool], part: TensorPart)</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Intermediate representation of an integral.</p> <p>Create new instance of IntegralIR(expression, rank, enabled_coefficients, part)</p> </dd>
</dl> <dl> 
<dt><b>enabled_coefficients: list[bool]</b></dt> 
<dd>Alias for field number 2</dd>
</dl>

<dl> 
<dt><b>expression: CommonExpressionIR</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>part: TensorPart</b></dt> 
<dd>Alias for field number 3</dd>
</dl>

<dl> 
<dt><b>rank: int</b></dt> 
<dd>Alias for field number 1</dd>
</dl>
<dl> 
<dt><b>class ffcx.ir.representation.QuadratureIR(cell_shape: str, points: npt.NDArray[np.float64], weights: npt.NDArray[np.float64])</b></dt> 
<dd>Bases: <b>NamedTuple</b> <p>Intermediate representation of a quadrature rule.</p> <p>Create new instance of QuadratureIR(cell_shape, points, weights)</p> </dd>
</dl> <dl> 
<dt><b>cell_shape: str</b></dt> 
<dd>Alias for field number 0</dd>
</dl>

<dl> 
<dt><b>points: ndarray[tuple[Any, ...], dtype[float64]]</b></dt> 
<dd>Alias for field number 1</dd>
</dl>

<dl> 
<dt><b>weights: ndarray[tuple[Any, ...], dtype[float64]]</b></dt> 
<dd>Alias for field number 2</dd>
</dl>
<dl> 
<dt><b>ffcx.ir.representation.basix_cell_from_string(string: str) -&gt; CellType</b></dt> 
<dd>Convert a string to a Basix CellType.</dd>
</dl><dl> 
<dt><b>ffcx.ir.representation.compute_ir(analysis: UFLData, object_names: dict[int, str], prefix: str, options: dict[str, DTypeLike | int | float | bool], visualise: bool) -&gt; DataIR</b></dt> 
<dd>Compute intermediate representation.</dd>
</dl><h2>FFCX.IR.REPRESENTATIONUTILS</h2>
<p>Utility functions for some code shared between representations.</p>
<p>Functions</p>
<table style="border-style: solid;"> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>create_quadrature_points_and_weights</b>(...[, ...])</td> <td>Create quadrature rule and return points and weights.</td> </tr> <tr style="border-bottom-style: solid;"> <td style="border-right-style: solid;"><b>integral_type_to_entity_dim</b>(integral_type, tdim)</td> <td>Given integral_type and domain tdim, return the tdim of the integration entity.</td> </tr> <tr> <td style="border-right-style: solid;"><b>map_integral_points</b>(points, integral_type, ...)</td> <td>Map points from reference entity to its parent reference cell.</td> </tr>
</table>
<p>Classes</p>
<table style="border-style: solid;"> <tr> <td style="border-right-style: solid;"><b>QuadratureRule</b>(points, weights[, tensor_factors])</td> <td>A quadrature rule.</td> </tr>
</table> <dl> 
<dt><b>class ffcx.ir.representationutils.QuadratureRule(points, weights, tensor_factors=None)</b></dt> 
<dd>Bases: <b>object</b> <p>A quadrature rule.</p> <p>Initialise.</p> </dd>
</dl> <dl> 
<dt><b>id()</b></dt> 
<dd>Return unique deterministic identifier. <p><b>Note:</b></p> </dd>
</dl> <p>This identifier is used to provide unique names to tables and symbols in generated code.</p><dl> 
<dt><b>ffcx.ir.representationutils.create_quadrature_points_and_weights(integral_type, cell, degree, rule, elements, use_tensor_product=False)</b></dt> 
<dd>Create quadrature rule and return points and weights.</dd>
</dl><dl> 
<dt><b>ffcx.ir.representationutils.integral_type_to_entity_dim(integral_type, tdim)</b></dt> 
<dd>Given integral_type and domain tdim, return the tdim of the integration entity.</dd>
</dl><dl> 
<dt><b>ffcx.ir.representationutils.map_integral_points(points, integral_type, cell, entity)</b></dt> 
<dd>Map points from reference entity to its parent reference cell.</dd>
</dl><ul> <li>Index</li> <li>Module Index</li> <li>Search Page</li>
</ul><h2>Author</h2>
<p>FEniCS Project</p> <h2>Copyright</h2>
<p>2026, FEniCS Project</p>
