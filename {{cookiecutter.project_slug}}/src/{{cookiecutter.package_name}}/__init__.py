"""
{{ cookiecutter.project_short_description }}
"""

__author__ = '{{ cookiecutter.author }}'
__email__ = '{{ cookiecutter.author_email }}'


# Version is defined in pyproject.toml, read it from the installed package metadata on demand.
# This is probably not necessary in most projects and can be deleted.
def __getattr__(name: str):
	if name == '__version__':
		from importlib.metadata import version, PackageNotFoundError

		try:
			value = version('{{ cookiecutter.project_slug }}')
		except PackageNotFoundError as e:
			raise AttributeError(f'{name!r} unavailable: package metadata not found') from e

		# Set the attribute value for future lookups.
		globals()['__version__'] = value
		return value

	raise AttributeError(f'module {__name__!r} has no attribute {name!r}')
