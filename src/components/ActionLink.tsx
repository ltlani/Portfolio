import type {ComponentProps} from 'react';
import {buttonVariants} from '@/components/quartz/ui/button';
import {cn} from '@/lib/quartz/utils';

/** Quartz button styling with native link semantics, as required by Base UI 1.9. */
export function ActionLink({variant = 'secondary', className, ...props}: ComponentProps<'a'> & {variant?: 'primary' | 'secondary'}) {
  return <a className={cn(buttonVariants({variant, size: 'lg'}), className)} {...props} />;
}
