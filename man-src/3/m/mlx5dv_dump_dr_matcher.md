---

title: "mlx5dv_dump_dr_matcher(3)"
name: "mlx5dv_dump_dr_matcher"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mlx5dv_dump_dr_matcher/"
description: "mlx5dv_dump_dr_domain – Dump DR Domain"
---

<p>mlx5dv_dump_dr_domain – Dump DR Domain</p>
<p>mlx5dv_dump_dr_table - Dump DR Table</p>
<p>mlx5dv_dump_dr_matcher - Dump DR Matcher</p>
<p>mlx5dv_dump_dr_rule - Dump DR Rule</p> <h2>SYNOPSIS</h2>
<dl> 
 
<dd> <pre>#include <b>&lt;infiniband/mlx5dv.h&gt;</b>
int mlx5dv_dump_dr_domain(FILE *fout, <b>struct</b> mlx5dv_dr_domain *domain);
int mlx5dv_dump_dr_table(FILE *fout, <b>struct</b> mlx5dv_dr_table *table);
int mlx5dv_dump_dr_matcher(FILE *fout, <b>struct</b> mlx5dv_dr_matcher *matcher);
int mlx5dv_dump_dr_rule(FILE *fout, <b>struct</b> mlx5dv_dr_rule *rule);
    </pre> </dd>
</dl><h2>DESCRIPTION</h2>
<p>The Dump API (mlx5dv_dump_*) allows the dumping of the existing rdma-core resources to the provided file. The output file format is vendor specific.</p>
<p><i>mlx5dv_dump_dr_domain()</i> dumps a DR Domain object properties to a specified file.</p>
<p><i>mlx5dv_dump_dr_table()</i> dumps a DR Table object properties to a specified file.</p>
<p><i>mlx5dv_dump_dr_matcher()</i> dumps a DR Matcher object properties to a specified file.</p>
<p><i>mlx5dv_dump_dr_rule()</i> dumps a DR Rule object properties to a specified file.</p> <h2>RETURN VALUE</h2>
<p>The API calls returns 0 on success, or the value of errno on failure (which indicates the failure reason). The calls are blocking - function returns only when all related resources info is written to the file.</p> <h2>AUTHOR</h2>
<p>Yevgeny Kliteynik <a href="mailto:kliteyn@mellanox.com">kliteyn@mellanox.com</a> Muhammad Sammar <a href="mailto:muhammads@mellanox.com">muhammads@mellanox.com</a></p>
