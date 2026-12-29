# Latent Space COWBOYS: a VAE-BO method I can actually buy into!

bayesian optimization

machine learning

opinion

research papers

Author

Austin Tripp

Published

2025-10-05

I am generally pessimistic about BO (Bayesian optimization) methods which use VAE embeddings as part of the model. Mostly this is because distance in a VAE’s latent space has no reason to correlate with distances in property space (unless trained for it), and because training with labels is basically deep kernel learning which usually overfits[^1]. However, I recently came across the paper “*Return of the Latent Space COWBOYS: Re-thinking the use of VAEs for Bayesian Optimisation of Structured Spaces*”[^2] and quite liked the idea, ending my long-standing streak of disliking every VAE-BO paper I read.

The key idea is basically to use the VAE as a tool for *acquisition function optimization only*: actual BO modelling is handled by an external model. This allows (some) continuous optimization methods to be used *without* requiring that the VAE’s latent space is a key feature of the model. They use the VAE + GP combo essentially as a *likelihood* function on the latent variable $z$[^3], and apply MCMC methods normally meant for posterior inference in Bayesian models.

Overall the idea is sound and I appreciated the experiments. That being said, I would have liked it if Tanimoto GP + Graph GA optimizer was included as a baseline to compare latent space vs non-latent space methods, but that doesn’t fundamentally change my evaluation of the paper.

## Footnotes

## Citation

BibTeX citation:

``` quarto-appendix-bibtex
@online{tripp2025,
  author = {Tripp, Austin},
  title = {Latent {Space} {COWBOYS:} A {VAE-BO} Method {I} Can Actually
    Buy Into!},
  date = {2025-10-05},
  url = {https://austintripp.ca/blog/2025-10-05-latent-space-cowboys/},
  langid = {en}
}
```

For attribution, please cite this work as:

Tripp, Austin. 2025. “Latent Space COWBOYS: A VAE-BO Method I Can Actually Buy Into!” October 5. <https://austintripp.ca/blog/2025-10-05-latent-space-cowboys/>.

[^1]: See *The promises and pitfalls of deep kernel learning* (<https://proceedings.mlr.press/v161/ober21a.html>)

[^2]: ICML 2025. See <https://arxiv.org/abs/2507.03910>

[^3]: Details in §5.1 of the paper
